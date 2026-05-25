"""
随机森林回归模型
使用 sklearn 的 RandomForestRegressor 实现。
"""

import numpy as np
from sklearn.ensemble import RandomForestRegressor as SkRF

from config.settings import MODEL_PARAMS
from models.base_model import BaseModel


class RFReg(BaseModel):
    """
    随机森林回归模型。

    使用示例：
        model = RFReg()
        model.train(X_train, y_train)
        preds = model.predict(X_test)
        importance = model.get_feature_importance()
    """

    def __init__(self):
        super().__init__(name="RandomForest")

    def train(self, X_train: np.ndarray, y_train: np.ndarray):
        """训练随机森林回归模型。"""
        self.logger.info("开始训练随机森林回归...")
        params = MODEL_PARAMS.get("rf_reg", {})
        self.model = SkRF(**params)
        self.model.fit(X_train, y_train)
        self.logger.info("随机森林训练完成")

    def predict(self, X_test: np.ndarray) -> np.ndarray:
        """随机森林预测。"""
        if self.model is None:
            raise RuntimeError("模型尚未训练，请先调用 train 方法")
        return self.model.predict(X_test)

    def get_feature_importance(self) -> np.ndarray:
        """
        获取特征重要性。

        返回：
            特征重要性数组
        """
        if self.model is None:
            raise RuntimeError("模型尚未训练")
        return self.model.feature_importances_
