"""
数据清洗模块
统一清洗所有爬虫数据：去重、缺失值处理、3σ 异常过滤、时间对齐。
"""

import numpy as np
import pandas as pd

from config.settings import OUTLIER_STD_THRESHOLD, MAX_MISSING_RATIO
from utils.logger import get_logger


class DataCleaner:
    """
    数据清洗器，负责清洗各爬虫数据并合并。

    使用示例：
        cleaner = DataCleaner()
        merged = cleaner.merge_all(price_df, mat_df, policy_df, macro_df)
    """

    def __init__(self):
        self.logger = get_logger("DataCleaner")

    def clean_price(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        清洗价格数据。

        参数：
            df: 爬虫原始价格 DataFrame

        返回：
            清洗后的 DataFrame
        """
        self.logger.info("清洗价格数据...")
        if df.empty:
            return df

        df = df.copy()
        # 统一列名
        df = self._rename_columns(df, {"时间": "date", "价格": "price"})

        # 时间列标准化
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

        # 数值列处理
        if "price" in df.columns:
            df["price"] = pd.to_numeric(df["price"], errors="coerce")

        # 去重
        df = df.drop_duplicates(subset=["date"])

        # 排序
        df = df.sort_values("date").reset_index(drop=True)

        self.logger.info(f"价格数据清洗完成，共 {len(df)} 条记录")
        return df

    def clean_material(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        清洗原材料数据。

        参数：
            df: 爬虫原始原材料 DataFrame

        返回：
            清洗后的 DataFrame
        """
        self.logger.info("清洗原材料数据...")
        if df.empty:
            return df

        df = df.copy()
        # 原材料按月，展开为日频（取该月平均值）
        df["月份"] = pd.to_datetime(df["月份"], errors="coerce")
        df["price"] = pd.to_numeric(df["价格"], errors="coerce")
        df["同比(%)"] = pd.to_numeric(df["同比(%)"], errors="coerce")

        df = df.drop_duplicates(subset=["原材料名", "月份"])
        df = df.sort_values("月份").reset_index(drop=True)

        self.logger.info(f"原材料数据清洗完成")
        return df

    def clean_policy(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        清洗政策数据。

        参数：
            df: 爬虫原始政策 DataFrame

        返回：
            清洗后的 DataFrame
        """
        self.logger.info("清洗政策数据...")
        if df.empty:
            return df

        df = df.copy()
        df["时间"] = pd.to_datetime(df["时间"], errors="coerce")
        df = df.drop_duplicates(subset=["政策标题"])
        df = df.sort_values("时间").reset_index(drop=True)

        self.logger.info(f"政策数据清洗完成，共 {len(df)} 条记录")
        return df

    def clean_macro(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        清洗宏观经济数据。

        参数：
            df: 爬虫原始宏观数据 DataFrame

        返回：
            清洗后的 DataFrame
        """
        self.logger.info("清洗宏观经济数据...")
        if df.empty:
            return df

        df = df.copy()
        df = self._rename_columns(df, {"时间": "date"})

        df["date"] = pd.to_datetime(df["date"], errors="coerce")

        # 数值列转换
        for col in ["供需差", "PMI", "汇率", "季节指数"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        df = df.drop_duplicates(subset=["date"])
        df = df.sort_values("date").reset_index(drop=True)

        self.logger.info(f"宏观经济数据清洗完成，共 {len(df)} 条记录")
        return df

    def merge_all(
        self,
        price_df: pd.DataFrame,
        mat_df: pd.DataFrame,
        policy_df: pd.DataFrame,
        macro_df: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        合并所有清洗后的数据为一张宽表。

        合并策略：
            - 以价格数据的时间轴为主表
            - 原材料：按月匹配
            - 政策：按月统计利好/利空数量
            - 宏观：按日左连接

        参数：
            price_df:   清洗后价格 DataFrame
            mat_df:     清洗后原材料 DataFrame
            policy_df:  清洗后政策 DataFrame
            macro_df:   清洗后宏观 DataFrame

        返回：
            合并后的宽表 DataFrame
        """
        self.logger.info("开始合并所有数据...")

        # 以价格为主表
        merged = price_df.copy()
        merged["year_month"] = merged["date"].dt.to_period("M")

        # ── 合并宏观数据（日频左连接） ──
        if not macro_df.empty:
            macro = macro_df.copy()
            macro = macro.drop_duplicates(subset=["date"])
            merged = pd.merge(merged, macro, on="date", how="left")

        # ── 合并原材料数据（按月平均） ──
        if not mat_df.empty:
            mat_agg = mat_df.groupby("月份").agg(
                原材料均价=("price", "mean"),
                平均同比=("同比(%)", "mean"),
            ).reset_index()
            mat_agg["year_month"] = mat_agg["月份"].dt.to_period("M")
            merged = pd.merge(merged, mat_agg, on="year_month", how="left")

        # ── 合并政策数据（按月统计） ──
        if not policy_df.empty:
            policy_df["year_month"] = policy_df["时间"].dt.to_period("M")
            policy_count = policy_df.groupby("year_month").size().reset_index(name="政策数量")
            merged = pd.merge(merged, policy_count, on="year_month", how="left")
            merged["政策数量"] = merged["政策数量"].fillna(0)

        # ── 缺失值处理 ──
        merged = self._fill_missing(merged)

        # ── 3σ 异常过滤（价格列） ──
        if "price" in merged.columns:
            merged = self._remove_outliers(merged, "price")

        # 丢弃 year_month 辅助列
        merged = merged.drop(columns=["year_month"], errors="ignore")

        # 日期设为索引
        merged = merged.set_index("date")

        self.logger.info(f"合并完成，最终数据: {merged.shape}")
        return merged

    # ──────────────── 内部辅助方法 ────────────────

    def _rename_columns(self, df: pd.DataFrame, mapping: dict) -> pd.DataFrame:
        """安全重命名列。"""
        rename_map = {k: v for k, v in mapping.items() if k in df.columns}
        if rename_map:
            df = df.rename(columns=rename_map)
        return df

    def _fill_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        """填充缺失值：数值列插值，类别列前向填充。"""
        # 丢弃缺失率过高的列
        before = df.shape[1]
        df = df.loc[:, df.isnull().mean() < MAX_MISSING_RATIO]
        dropped = before - df.shape[1]
        if dropped:
            self.logger.warning(f"丢弃 {dropped} 个缺失率过高的列")

        # 数值列用插值
        num_cols = df.select_dtypes(include=[np.number]).columns
        for col in num_cols:
            if df[col].isnull().any():
                df[col] = df[col].interpolate(method="linear", limit_direction="both")
                df[col] = df[col].fillna(df[col].median())

        # 非数值列前向填充
        cat_cols = df.select_dtypes(exclude=[np.number]).columns
        df[cat_cols] = df[cat_cols].fillna(method="ffill").fillna("未知")

        return df

    def _remove_outliers(self, df: pd.DataFrame, col: str) -> pd.DataFrame:
        """
        3σ 原则去除异常值。

        参数：
            df: 数据框
            col: 要过滤的列名

        返回：
            过滤后的 DataFrame
        """
        mean = df[col].mean()
        std = df[col].std()
        lower = mean - OUTLIER_STD_THRESHOLD * std
        upper = mean + OUTLIER_STD_THRESHOLD * std

        before = len(df)
        df = df[(df[col] >= lower) & (df[col] <= upper)]
        removed = before - len(df)
        if removed:
            self.logger.info(f"3σ 异常过滤移除 {removed} 条记录")
        return df
