"""
数据集管理模块
提供数据集的加载、保存、训练/测试集划分功能。
"""

import pickle
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from config.settings import DATA_SAVE_PATH, TEST_SIZE, RANDOM_SEED
from utils.logger import get_logger


class DatasetManager:
    """
    数据集管理器。

    使用示例：
        dm = DatasetManager()
        dm.save_df(df, "processed")
        loaded = dm.load_df("processed")
        X_train, X_test, y_train, y_test = dm.split_train_test(X, y)
    """

    def __init__(self):
        self.logger = get_logger("DatasetManager")
        self.save_dir = DATA_SAVE_PATH

    def save_df(self, df: pd.DataFrame, name: str, fmt: str = "parquet") -> Path:
        """
        保存 DataFrame 到磁盘。

        参数：
            df: 要保存的 DataFrame
            name: 文件名（不含扩展名）
            fmt: 格式，支持 parquet（默认）、csv、pkl

        返回：
            保存的文件路径
        """
        self.save_dir.mkdir(parents=True, exist_ok=True)

        if fmt == "parquet":
            path = self.save_dir / f"{name}.parquet"
            df.to_parquet(path, index=True)
        elif fmt == "csv":
            path = self.save_dir / f"{name}.csv"
            df.to_csv(path, encoding="utf-8-sig")
        elif fmt == "pkl":
            path = self.save_dir / f"{name}.pkl"
            with open(path, "wb") as f:
                pickle.dump(df, f)
        else:
            raise ValueError(f"不支持的格式: {fmt}，支持 parquet/csv/pkl")

        self.logger.info(f"数据已保存: {path} (shape={df.shape})")
        return path

    def load_df(self, name: str, fmt: str = "parquet") -> pd.DataFrame:
        """
        从磁盘加载 DataFrame。

        参数：
            name: 文件名（不含扩展名）
            fmt: 格式，与 save_df 对应

        返回：
            加载的 DataFrame
        """
        if fmt == "parquet":
            path = self.save_dir / f"{name}.parquet"
            df = pd.read_parquet(path)
        elif fmt == "csv":
            path = self.save_dir / f"{name}.csv"
            df = pd.read_csv(path, encoding="utf-8-sig")
        elif fmt == "pkl":
            path = self.save_dir / f"{name}.pkl"
            with open(path, "rb") as f:
                df = pickle.load(f)
        else:
            raise ValueError(f"不支持的格式: {fmt}")

        self.logger.info(f"数据已加载: {path} (shape={df.shape})")
        return df

    def split_train_test(
        self, X: np.ndarray, y: np.ndarray, test_size: float = None
    ) -> tuple:
        """
        划分训练集和测试集（保留时间顺序）。

        参数：
            X: 特征矩阵
            y: 目标数组
            test_size: 测试集比例，默认使用 settings 中的 TEST_SIZE

        返回：
            (X_train, X_test, y_train, y_test)
        """
        if test_size is None:
            test_size = TEST_SIZE

        split_idx = int(len(X) * (1 - test_size))

        # 时间序列数据用顺序切分（避免未来数据泄露）
        X_train, X_test = X[:split_idx], X[split_idx:]
        y_train, y_test = y[:split_idx], y[split_idx:]

        self.logger.info(
            f"数据集划分: 训练集 {X_train.shape[0]} 条, 测试集 {X_test.shape[0]} 条"
        )
        return X_train, X_test, y_train, y_test
