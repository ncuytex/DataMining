"""
XGBoost 回归模型
使用 xgboost 库实现。
"""

import numpy as np

from config.settings import MODEL_PARAMS
from models.base_model import BaseModel


class XGBReg(BaseModel):
    """
    XGBoost 回归模型。

    使用示例：
        model = XGBReg()
        model.train(X_train, y_train)
        preds = model.predict(X_test)
    """

    def __init__(self):
        super().__init__(name="XGBoost")

    def train(self, X_train: np.ndarray, y_train: np.ndarray):
        """训练 XGBoost 回归模型。"""
        self.logger.info("开始训练 XGBoost 回归...")
        try:
            import xgboost as xgb
        except ImportError:
            self.logger.error("xgboost 未安装，请执行: pip install xgboost")
            raise

        params = MODEL_PARAMS.get("xgb_reg", {})
        self.model = xgb.XGBRegressor(**params)
        self.model.fit(X_train, y_train)
        self.logger.info("XGBoost 训练完成")

    def predict(self, X_test: np.ndarray) -> np.ndarray:
        """XGBoost 预测。"""
        if self.model is None:
            raise RuntimeError("模型尚未训练，请先调用 train 方法")
        return self.model.predict(X_test)
