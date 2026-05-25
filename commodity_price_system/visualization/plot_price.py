"""
历史价格与预测曲线绘制模块
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd

from utils.logger import get_logger


def plot_history_and_predict(
    history_df: pd.DataFrame,
    pred_dict: dict,
    product_name: str = "商品",
    figsize: tuple = (14, 6),
):
    """
    绘制历史价格与多模型预测对比曲线。

    参数：
        history_df: 历史价格 DataFrame，需包含 date 列（或时间索引）和价格列
        pred_dict: 字典 {模型名称: 预测值数组}，例如 {"LinearReg": pred_array}
        product_name: 商品名称，用于标题
        figsize: 图像尺寸
    """
    logger = get_logger("plot_price")

    # 获取历史日期和价格
    if "date" in history_df.columns:
        dates = pd.to_datetime(history_df["date"])
    else:
        dates = pd.to_datetime(history_df.index)

    if "price" in history_df.columns:
        prices = history_df["price"].values
    else:
        # 取第一个数值列
        num_col = history_df.select_dtypes(include=[np.number]).columns[0]
        prices = history_df[num_col].values
        logger.warning(f"未找到 price 列，使用 {num_col}")

    fig, ax = plt.subplots(figsize=figsize)

    # 绘制历史价格
    ax.plot(dates, prices, color="#1f77b4", linewidth=1.5, label="历史价格", alpha=0.8)
    ax.scatter(dates, prices, color="#1f77b4", s=8, alpha=0.4)

    # 绘制各模型预测（水平线扩展）
    colors = ["#d62728", "#2ca02c", "#ff7f0e", "#9467bd", "#8c564b"]
    last_date = dates.iloc[-1] if hasattr(dates, "iloc") else dates[-1]

    for i, (model_name, pred_values) in enumerate(pred_dict.items()):
        if pred_values is None or len(pred_values) == 0:
            continue
        preds = np.asarray(pred_values).flatten()
        pred_dates = pd.date_range(
            start=last_date + pd.Timedelta(days=1), periods=len(preds), freq="D"
        )
        color = colors[i % len(colors)]
        ax.plot(
            pred_dates, preds, color=color, linewidth=1.5,
            linestyle="--", marker="o", markersize=3,
            label=f"{model_name} 预测",
        )

    # 分隔线标记训练/预测区间
    ax.axvline(x=last_date, color="gray", linestyle=":", alpha=0.6)
    ax.text(last_date, ax.get_ylim()[1], "← 历史 | 预测 →",
            ha="center", va="bottom", fontsize=10, color="gray")

    # 格式
    ax.set_title(f"{product_name} — 历史价格与预测", fontsize=14, fontweight="bold")
    ax.set_xlabel("日期", fontsize=11)
    ax.set_ylabel("价格", fontsize=11)
    ax.legend(loc="best", fontsize=9, framealpha=0.9)
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    fig.autofmt_xdate()

    plt.tight_layout()
    plt.show()
    logger.info("历史价格与预测曲线已绘制")
