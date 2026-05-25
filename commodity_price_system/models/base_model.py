"""
模型基类模块
定义所有模型统一的 train、predict、evaluate 接口。
"""

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from utils.logger import get_logger


class BaseModel:
    """
    模型基类，所有具体模型需继承此类并实现 train 和 predict。

    属性：
        model: 内部训练的模型对象
        name: 模型名称（用于日志和可视化）
        logger: 日志记录器
    """

    def __init__(self, name: str = "BaseModel"):
        """
        参数：
            name: 模型显示名称
        """
        self.model = None
        self.name = name
        self.logger = get_logger(name)

    def train(self, X_train: np.ndarray, y_train: np.ndarray):
        """
        训练模型。

        参数：
            X_train: 训练特征 (n_samples, n_features)
            y_train: 训练目标 (n_samples,)
        """
        raise NotImplementedError("子类必须实现 train 方法")

    def predict(self, X_test: np.ndarray) -> np.ndarray:
        """
        预测。

        参数：
            X_test: 测试特征 (n_samples, n_features)

        返回：
            预测值数组 (n_samples,)
        """
        raise NotImplementedError("子类必须实现 predict 方法")

    def evaluate(self, y_true: np.ndarray, y_pred: np.ndarray) -> dict:
        """
        评估模型性能。

        参数：
            y_true: 真实值
            y_pred: 预测值

        返回：
            评估指标字典，包含 MAE、MSE、RMSE、R²
        """
        mae = mean_absolute_error(y_true, y_pred)
        mse = mean_squared_error(y_true, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_true, y_pred)

        metrics = {
            "MAE": round(mae, 4),
            "MSE": round(mse, 4),
            "RMSE": round(rmse, 4),
            "R²": round(r2, 4),
        }

        self.logger.info(
            f"评估结果 | MAE={metrics['MAE']} | MSE={metrics['MSE']} "
            f"| RMSE={metrics['RMSE']} | R²={metrics['R²']}"
        )
        return metrics
