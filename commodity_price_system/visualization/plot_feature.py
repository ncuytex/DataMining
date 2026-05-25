"""
特征相关性与重要性可视化模块
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from utils.logger import get_logger


def plot_correlation(df: pd.DataFrame, figsize: tuple = (12, 10)):
    """
    绘制特征相关性热力图。

    参数：
        df: 包含特征和目标列的数据框
        figsize: 图像尺寸
    """
    logger = get_logger("plot_feature")
    logger.info("绘制特征相关性热力图...")

    # 仅选择数值列
    num_df = df.select_dtypes(include=[np.number])
    if num_df.shape[1] < 2:
        logger.warning("数值列不足，无法绘制相关性热图")
        return

    corr = num_df.corr()

    fig, ax = plt.subplots(figsize=figsize)

    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    sns.heatmap(
        corr, mask=mask, annot=True, fmt=".2f", cmap="RdBu_r",
        center=0, square=True, linewidths=0.5,
        cbar_kws={"shrink": 0.8},
        ax=ax,
    )

    ax.set_title("特征相关性热力图", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


def plot_feature_importance(
    model,
    feature_names: list = None,
    top_n: int = 20,
    figsize: tuple = (10, 8),
):
    """
    绘制模型特征重要性（支持随机森林、XGBoost 等树模型）。

    参数：
        model: 已训练的模型对象（需有 feature_importances_ 属性）
        feature_names: 特征名称列表
        top_n: 显示前 N 个重要特征
        figsize: 图像尺寸
    """
    logger = get_logger("plot_feature")
    logger.info("绘制特征重要性图...")

    # 获取特征重要性
    if hasattr(model, "feature_importances_"):
        importances = model.feature_importances_
    elif hasattr(model, "coef_"):
        importances = np.abs(model.coef_)
        if importances.ndim > 1:
            importances = importances[0]
    else:
        logger.warning("模型不支持特征重要性或系数")
        return

    if feature_names is None:
        feature_names = [f"特征_{i}" for i in range(len(importances))]

    # 排序取 top N
    indices = np.argsort(importances)[::-1][:top_n]
    top_names = [feature_names[i] for i in indices]
    top_vals = importances[indices]

    fig, ax = plt.subplots(figsize=figsize)
    bars = ax.barh(range(len(top_vals)), top_vals[::-1], color="steelblue")
    ax.set_yticks(range(len(top_vals)))
    ax.set_yticklabels(top_names[::-1])
    ax.set_xlabel("特征重要性", fontsize=11)
    ax.set_title("特征重要性排序", fontsize=14, fontweight="bold")
    ax.grid(True, axis="x", alpha=0.3)

    # 在柱状图上标注值
    for bar, val in zip(bars, top_vals[::-1]):
        ax.text(val + val * 0.02, bar.get_y() + bar.get_height() / 2,
                f"{val:.4f}", va="center", fontsize=8)

    plt.tight_layout()
    plt.show()
