"""
多模型对比可视化模块
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from utils.logger import get_logger


def plot_model_comparison(results_dict: dict, figsize: tuple = (14, 10)):
    """
    绘制多模型性能对比图（含柱状图和雷达图）。

    参数：
        results_dict: 字典，结构为 {
            "模型名": {
                "metrics": {"MAE": ..., "MSE": ..., "RMSE": ..., "R²": ...},
                "y_true": array,
                "y_pred": array,
            }
        }
        figsize: 图像尺寸
    """
    logger = get_logger("plot_compare")
    logger.info("绘制多模型对比图...")

    if not results_dict:
        logger.warning("无对比数据")
        return

    model_names = list(results_dict.keys())
    metrics_names = ["MAE", "MSE", "RMSE", "R²"]

    # 提取指标矩阵
    metrics_matrix = []
    for name in model_names:
        m = results_dict[name].get("metrics", {})
        metrics_matrix.append([m.get(k, 0) for k in metrics_names])
    metrics_df = pd.DataFrame(metrics_matrix, index=model_names, columns=metrics_names)

    fig, axes = plt.subplots(2, 2, figsize=figsize)

    # ── 1. 指标柱状图 ──
    ax1 = axes[0, 0]
    x = np.arange(len(model_names))
    width = 0.2
    for i, metric in enumerate(metrics_names):
        ax1.bar(x + i * width, metrics_df[metric], width, label=metric)

    ax1.set_xlabel("模型", fontsize=10)
    ax1.set_ylabel("指标值", fontsize=10)
    ax1.set_title("各模型评估指标对比", fontsize=12, fontweight="bold")
    ax1.set_xticks(x + width * 1.5)
    ax1.set_xticklabels(model_names, rotation=15, ha="right")
    ax1.legend(fontsize=8)
    ax1.grid(True, alpha=0.3, axis="y")

    # ── 2. R² 排名 ──
    ax2 = axes[0, 1]
    r2_sorted = metrics_df["R²"].sort_values(ascending=True)
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(r2_sorted)))
    ax2.barh(range(len(r2_sorted)), r2_sorted.values, color=colors[::-1])
    ax2.set_yticks(range(len(r2_sorted)))
    ax2.set_yticklabels(r2_sorted.index)
    ax2.set_xlabel("R² 分数", fontsize=10)
    ax2.set_title("模型 R² 排名", fontsize=12, fontweight="bold")
    ax2.set_xlim(0, 1)
    ax2.axvline(x=0, color="black", linewidth=0.5)
    ax2.grid(True, alpha=0.3, axis="x")

    # ── 3. 预测 vs 真实散点图 ──
    ax3 = axes[1, 0]
    colors_cycle = ["#1f77b4", "#d62728", "#2ca02c", "#ff7f0e", "#9467bd"]
    for i, name in enumerate(model_names):
        y_true = results_dict[name].get("y_true")
        y_pred = results_dict[name].get("y_pred")
        if y_true is not None and y_pred is not None:
            ax3.scatter(y_true, y_pred, alpha=0.4, s=10,
                       color=colors_cycle[i % len(colors_cycle)], label=name)

    # 理想线 y = x
    all_vals = []
    for name in model_names:
        for k in ["y_true", "y_pred"]:
            v = results_dict[name].get(k)
            if v is not None:
                all_vals.extend(v.flatten())
    if all_vals:
        vmin, vmax = min(all_vals), max(all_vals)
        ax3.plot([vmin, vmax], [vmin, vmax], "r--", linewidth=1, alpha=0.6, label="理想线")

    ax3.set_xlabel("真实值", fontsize=10)
    ax3.set_ylabel("预测值", fontsize=10)
    ax3.set_title("预测值 vs 真实值", fontsize=12, fontweight="bold")
    ax3.legend(fontsize=8)
    ax3.grid(True, alpha=0.3)

    # ── 4. 误差箱线图 ──
    ax4 = axes[1, 1]
    error_data = []
    valid_names = []
    for name in model_names:
        y_true = results_dict[name].get("y_true")
        y_pred = results_dict[name].get("y_pred")
        if y_true is not None and y_pred is not None:
            error = np.asarray(y_pred).flatten() - np.asarray(y_true).flatten()
            error_data.append(error)
            valid_names.append(name)

    if error_data:
        bp = ax4.boxplot(error_data, labels=valid_names, patch_artist=True)
        for patch, color in zip(bp["boxes"], colors_cycle[:len(error_data)]):
            patch.set_facecolor(color)
            patch.set_alpha(0.5)
        ax4.axhline(y=0, color="red", linestyle="--", linewidth=0.8)
        ax4.set_title("预测误差分布", fontsize=12, fontweight="bold")
        ax4.set_ylabel("误差 (预测 - 真实)", fontsize=10)
        ax4.grid(True, alpha=0.3, axis="y")
        ax4.set_xticklabels(valid_names, rotation=15, ha="right")

    plt.tight_layout()
    plt.show()
    logger.info("模型对比图已绘制")
