"""
线性回归模型
使用 sklearn 的 LinearRegression 实现。
"""

import numpy as np
from sklearn.linear_model import LinearRegression as SkLinearReg

from models.base_model import BaseModel


class LinearReg(BaseModel):
    """
    线性回归模型。

    使用示例：
        model = LinearReg()
        model.train(X_train, y_train)
        preds = model.predict(X_test)
        metrics = model.evaluate(y_test, preds)
    """

    def __init__(self):
        super().__init__(name="LinearRegression")

    def train(self, X_train: np.ndarray, y_train: np.ndarray):
        """训练线性回归模型。"""
        self.logger.info("开始训练线性回归...")
        self.model = SkLinearReg()
        self.model.fit(X_train, y_train)
        self.logger.info("线性回归训练完成")

    def predict(self, X_test: np.ndarray) -> np.ndarray:
        """线性回归预测。"""
        if self.model is None:
            raise RuntimeError("模型尚未训练，请先调用 train 方法")
        return self.model.predict(X_test)
