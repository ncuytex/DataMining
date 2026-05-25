"""
决策树回归模型
使用 sklearn 的 DecisionTreeRegressor 实现。
"""

import numpy as np
from sklearn.tree import DecisionTreeRegressor as SkTree

from config.settings import MODEL_PARAMS
from models.base_model import BaseModel


class TreeReg(BaseModel):
    """
    决策树回归模型。

    使用示例：
        model = TreeReg()
        model.train(X_train, y_train)
        preds = model.predict(X_test)
    """

    def __init__(self):
        super().__init__(name="DecisionTree")

    def train(self, X_train: np.ndarray, y_train: np.ndarray):
        """训练决策树回归模型。"""
        self.logger.info("开始训练决策树回归...")
        params = MODEL_PARAMS.get("tree_reg", {})
        self.model = SkTree(**params)
        self.model.fit(X_train, y_train)
        self.logger.info("决策树训练完成")

    def predict(self, X_test: np.ndarray) -> np.ndarray:
        """决策树预测。"""
        if self.model is None:
            raise RuntimeError("模型尚未训练，请先调用 train 方法")
        return self.model.predict(X_test)
