"""
ARIMA 时间序列模型
使用 statsmodels 实现，仅基于价格历史做时序预测（不使用特征）。
"""

import numpy as np
import pandas as pd

from config.settings import MODEL_PARAMS
from models.base_model import BaseModel


class ARIMAModel(BaseModel):
    """
    ARIMA 时间序列模型。

    注意：ARIMA 不使用特征矩阵 X，而是直接从价格序列学习。
    调用 train 时 X 可传 None。

    使用示例：
        model = ARIMAModel()
        model.train(None, y_train)          # y_train 是价格序列
        preds = model.predict(n_steps=30)
    """

    def __init__(self):
        super().__init__(name="ARIMA")
        self.history = None
        self.order = None
        self.seasonal_order = None

    def train(self, X_train, y_train: np.ndarray):
        """
        训练 ARIMA 模型。

        参数：
            X_train: 不使用，可传 None
            y_train: 一维价格序列
        """
        self.logger.info("开始训练 ARIMA 模型...")
        try:
            from statsmodels.tsa.arima.model import ARIMA as StatsARIMA
            from statsmodels.tsa.statespace.sarimax import SARIMAX
        except ImportError:
            self.logger.error("statsmodels 未安装，请执行: pip install statsmodels")
            raise

        params = MODEL_PARAMS.get("arima", {})
        self.order = params.get("order", (2, 1, 2))
        self.seasonal_order = params.get("seasonal_order", (1, 1, 1, 12))

        self.history = np.asarray(y_train)

        try:
            # 尝试带季节性的 SARIMAX
            self.model = SARIMAX(
                self.history,
                order=self.order,
                seasonal_order=self.seasonal_order,
                enforce_stationarity=False,
                enforce_invertibility=False,
            )
            self.model = self.model.fit(disp=False, maxiter=200)
            self.logger.info("SARIMAX 模型训练完成")
        except Exception as e:
            self.logger.warning(f"SARIMAX 训练失败 ({e})，回退到 ARIMA...")
            try:
                arima_model = StatsARIMA(self.history, order=self.order)
                self.model = arima_model.fit()
                self.logger.info("ARIMA 模型训练完成")
            except Exception as e2:
                self.logger.error(f"ARIMA 也失败: {e2}")
                raise

    def predict(self, X_test=None, n_steps: int = 30) -> np.ndarray:
        """
        ARIMA 预测。

        参数：
            X_test: 不使用，可传 None
            n_steps: 预测步数

        返回：
            预测值数组
        """
        if self.model is None:
            raise RuntimeError("模型尚未训练，请先调用 train 方法")
        forecast = self.model.forecast(steps=n_steps)
        return np.asarray(forecast)
