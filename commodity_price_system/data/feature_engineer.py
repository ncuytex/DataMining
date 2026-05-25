"""
特征工程模块
将清洗后的数据转换为模型可用的特征矩阵。
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder

from utils.logger import get_logger


class FeatureEngineer:
    """
    特征工程处理器。

    使用示例：
        fe = FeatureEngineer()
        X, y = fe.transform(merged_df)
    """

    def __init__(self):
        self.logger = get_logger("FeatureEngineer")
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self._fitted = False

    def transform(self, df: pd.DataFrame, target_col: str = "price") -> tuple:
        """
        完整特征工程流水线：编码 → 时序特征 → 标准化 → 筛选。

        参数：
            df: 清洗合并后的宽表 DataFrame
            target_col: 目标列名，默认为 "price"

        返回：
            (X, y) 特征矩阵和目标数组
        """
        self.logger.info(f"开始特征工程，输入 shape: {df.shape}")
        df = df.copy()

        # 分离目标变量
        if target_col in df.columns:
            y = df[target_col].values
            X_df = df.drop(columns=[target_col])
        else:
            y = None
            X_df = df

        # 1. 政策 OneHot 编码（如果存在分类列）
        X_df = self._encode_categorical(X_df)

        # 2. 添加时间特征
        X_df = self._add_time_features(X_df)

        # 3. 滞后特征
        X_df = self._add_lag_features(X_df)

        # 4. 滚动窗口特征
        X_df = self._add_rolling_features(X_df)

        # 5. 丢弃剩余的非数值列
        non_numeric = X_df.select_dtypes(exclude=[np.number]).columns
        if len(non_numeric) > 0:
            self.logger.info(f"丢弃非数值列: {list(non_numeric)}")
            X_df = X_df.drop(columns=non_numeric)

        # 6. 处理无穷值和剩余缺失值
        X_df = X_df.replace([np.inf, -np.inf], np.nan)
        X_df = X_df.fillna(X_df.median())

        # 7. 标准化
        X_scaled = self.scaler.fit_transform(X_df)
        self._fitted = True

        self.logger.info(f"特征工程完成，X shape: {X_scaled.shape}")
        return X_scaled, y

    def select_features(self, X, y, threshold: float = 0.05) -> np.ndarray:
        """
        基于相关系数筛选特征。

        参数：
            X: 特征矩阵
            y: 目标数组
            threshold: 相关性阈值（绝对值），低于此值丢弃

        返回：
            筛选后的特征矩阵
        """
        self.logger.info(f"特征筛选，相关性阈值: {threshold}")
        df = pd.DataFrame(X)
        df["target"] = y
        corr = df.corr()["target"].abs().drop("target")

        selected = corr[corr >= threshold].index.tolist()
        self.logger.info(f"保留 {len(selected)}/{len(corr)} 个特征")
        return df[selected].values

    # ──────────────── 内部方法 ────────────────

    def _encode_categorical(self, df: pd.DataFrame) -> pd.DataFrame:
        """对分类列进行编码：标签编码或 OneHot。"""
        # 政策相关列 OneHot
        policy_cols = [c for c in df.columns if "政策" in c or "影响" in c]
        for col in policy_cols:
            dummies = pd.get_dummies(df[col], prefix=col, dummy_na=False)
            df = pd.concat([df, dummies], axis=1)
            df = df.drop(columns=[col])

        # 其他 object 列标签编码
        for col in df.select_dtypes(include=["object", "category"]).columns:
            if df[col].nunique() < 20:
                le = LabelEncoder()
                df[col] = df[col].astype(str)
                df[col] = le.fit_transform(df[col])
                self.label_encoders[col] = le
            else:
                # 基数太高直接丢弃
                self.logger.warning(f"高基数列丢弃: {col}")
                df = df.drop(columns=[col])

        return df

    def _add_time_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """从时间索引提取月份、季度、星期等特征。"""
        if not isinstance(df.index, pd.DatetimeIndex):
            try:
                df.index = pd.to_datetime(df.index)
            except Exception:
                return df

        df["month"] = df.index.month
        df["quarter"] = df.index.quarter
        df["dayofyear"] = df.index.dayofyear
        df["weekday"] = df.index.weekday
        df["is_month_end"] = df.index.is_month_end.astype(int)
        df["is_month_start"] = df.index.is_month_start.astype(int)

        # 季度虚拟变量
        df = pd.concat([
            df,
            pd.get_dummies(df["quarter"], prefix="q", dtype=int)
        ], axis=1)

        return df

    def _add_lag_features(self, df: pd.DataFrame, lags: list = None) -> pd.DataFrame:
        """添加滞后特征。"""
        if lags is None:
            lags = [1, 3, 7, 14, 30]

        price_cols = [c for c in df.columns if "price" in c.lower()]
        for col in price_cols:
            for lag in lags:
                if lag < len(df):
                    df[f"{col}_lag_{lag}"] = df[col].shift(lag)

        return df

    def _add_rolling_features(self, df: pd.DataFrame, windows: list = None) -> pd.DataFrame:
        """添加滚动窗口统计特征。"""
        if windows is None:
            windows = [7, 14, 30]

        price_cols = [c for c in df.columns if "price" in c.lower()]
        for col in price_cols:
            for w in windows:
                if w < len(df):
                    df[f"{col}_ma_{w}"] = df[col].rolling(w).mean()
                    df[f"{col}_std_{w}"] = df[col].rolling(w).std()
                    df[f"{col}_max_{w}"] = df[col].rolling(w).max()
                    df[f"{col}_min_{w}"] = df[col].rolling(w).min()

        return df
