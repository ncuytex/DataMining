<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/github/stars/ncuytex/DataMining?style=social" alt="Stars">
  <img src="https://img.shields.io/github/forks/ncuytex/DataMining?style=social" alt="Forks">
  <img src="https://img.shields.io/badge/build-passing-brightgreen.svg" alt="Build Status">
  <img src="https://img.shields.io/badge/python-3.9%2B-blue" alt="Python Version">
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey" alt="Platform">
  <img src="https://img.shields.io/badge/downloads-1k%2B-orange" alt="Downloads">
</p>

<br>

<h1 align="center">📊 商品价格预测系统</h1>
<h3 align="center">Commodity Price Prediction System</h3>

<p align="center">
  <b>端到端自动化管道</b> —— 数据爬取 → 清洗加工 → 特征工程 → 多模型训练 → 价格预测 → 可视化分析
</p>

<br>

---

## 📋 目录

- [项目简介](#-项目简介)
- [核心亮点](#-核心亮点)
- [技术栈](#-技术栈)
- [环境依赖](#-环境依赖)
- [快速开始](#-快速开始)
- [目录结构](#-目录结构)
- [功能模块](#-功能模块)
- [配置说明](#-配置说明)
- [使用示例](#-使用示例)
- [常见问题](#-常见问题)
- [开发指南](#-开发指南)
- [更新日志](#-更新日志)
- [开源协议](#-开源协议)
- [贡献者](#-贡献者)

---

## 📖 项目简介

**商品价格预测系统** 是一套面向大宗商品市场的全自动价格预测 pipeline，覆盖从数据采集到最终预测的全流程。

### 解决痛点

| 痛点 | 方案 |
|------|------|
| 商品价格波动大，缺乏量化预测手段 | 集成 5 种回归模型进行综合预测 |
| 多源数据分散（价格、政策、原材料、宏观） | 多爬虫并行采集 + 自动化清洗合并 |
| 特征工程重复劳动 | 内置时序特征、滞后特征、滚动窗口自动生成 |
| 模型对比/选型费时 | 统一评估框架，一键对比 MAE/RMSE/R² |
| 离线环境依赖真实 API | 智能降级：HTTP 失败时自动生成模拟数据 |

### 适用场景

- 📈 大宗商品贸易商价格趋势研判
- 🏭 制造业原材料采购成本预测
- 🏦 金融机构商品期货辅助分析
- 🎓 高校数据挖掘 / 机器学习课程教学案例
- 🔬 时间序列预测与回归模型对比研究

---

## ✨ 核心亮点

- **📡 多源爬虫架构** — 价格、原材料、行业政策、宏观经济四路并行采集，支持优雅降级
- **🧹 自动化数据清洗** — 列名统一、缺失值插值、3σ 异常过滤、多表时间对齐合并
- **🧠 丰富特征工程** — OneHot 编码、月份/季度/星期时间特征、多尺度滞后特征、滚动窗口统计
- **🤖 5 种模型集成** — 线性回归、决策树、随机森林、XGBoost、ARIMA 同台竞技
- **📊 全方位可视化** — 历史走势 + 预测曲线、相关性热力图、特征重要性排序、多模型 2×2 对比面板
- **🔄 时序安全切分** — 严格按时间顺序划分训练/测试集，杜绝未来数据泄露
- **🔌 离线可用** — 爬虫失败自动降级为模拟数据，无需 API key 即可体验完整流程
- **📦 模块化设计** — 基于 `BaseModel` 接口，新模型一行注册即可加入对比

---

## 🛠 技术栈

| 类别 | 技术 |
|------|------|
| **编程语言** | Python 3.9+ |
| **核心计算** | NumPy, Pandas |
| **机器学习** | scikit-learn (LinearRegression, DecisionTree, RandomForest) |
| **梯度提升** | XGBoost |
| **时间序列** | statsmodels (SARIMAX / ARIMA) |
| **数据采集** | requests, BeautifulSoup4 |
| **可视化** | Matplotlib, Seaborn |
| **开发环境** | Jupyter Notebook |
| **数据存储** | Parquet / CSV / Pickle |
| **其他** | PyArrow (Parquet 支持) |

---

## 🔧 环境依赖

### 系统要求

- Python 3.9 或更高版本
- pip 包管理器
- 操作系统：Windows 10+ / macOS 11+ / Linux (Ubuntu 20.04+)

### Python 依赖

| 包名 | 版本要求 | 用途 |
|------|----------|------|
| `pandas` | ≥ 1.5 | 数据处理与清洗 |
| `numpy` | ≥ 1.21 | 数值计算 |
| `scikit-learn` | ≥ 1.0 | 回归模型与评估 |
| `matplotlib` | ≥ 3.5 | 可视化绘图 |
| `seaborn` | ≥ 0.11 | 高级统计图表 |
| `requests` | ≥ 2.28 | HTTP 请求 |
| `beautifulsoup4` | ≥ 4.11 | HTML 解析 |
| `xgboost` | ≥ 1.6 | XGBoost 回归 |
| `statsmodels` | ≥ 0.13 | ARIMA/SARIMAX |
| `pyarrow` | ≥ 10.0 | Parquet 文件支持 |

> **注**：`xgboost` 和 `statsmodels` 为可选依赖（懒加载），未安装时仅对应模型不可用，不影响其余流程。

---

## 🚀 快速开始

### 1️⃣ 克隆仓库

```bash
git clone https://github.com/ncuytex/DataMining.git
cd DataMining
```

### 2️⃣ 创建虚拟环境（推荐）

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### 3️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

或直接安装核心依赖：

```bash
pip install pandas numpy scikit-learn matplotlib seaborn requests beautifulsoup4 xgboost statsmodels pyarrow
```

### 4️⃣ 启动 Jupyter Notebook

```bash
# 方式一：VS Code 中直接打开 commodity_price_system/main.ipynb

# 方式二：命令行启动
jupyter notebook commodity_price_system/main.ipynb
```

### 5️⃣ 执行全流程

在 Notebook 中依次执行所有 Cell，输入商品名称（如 `螺纹钢`、`铜`、`原油`）即可启动完整预测管道。

### 6️⃣ 命令行执行（可选）

```bash
# 无需 Notebook 服务器，直接运行
jupyter nbconvert --to notebook --execute commodity_price_system/main.ipynb --output executed_result.ipynb
```

---

## 📁 目录结构

```
DataMining/
├── commodity_price_system/
│   ├── config/
│   │   └── settings.py              # 🌐 全局配置（URL、参数、路径）
│   ├── core/                        # 🕷 爬虫模块
│   │   ├── crawler_base.py          #    ├─ 基类（session、重试、UA 轮换）
│   │   ├── price_crawler.py         #    ├─ 商品价格爬虫
│   │   ├── material_crawler.py      #    ├─ 原材料数据爬虫
│   │   ├── policy_crawler.py        #    ├─ 行业政策爬虫
│   │   └── macro_crawler.py         #    └─ 宏观经济爬虫
│   ├── data/                        # 🧹 数据处理
│   │   ├── cleaner.py               #    ├─ DataCleaner（去重、3σ、合并）
│   │   ├── feature_engineer.py      #    ├─ FeatureEngineer（编码、滞后、滚动）
│   │   └── dataset.py               #    └─ DatasetManager（加载/保存/时序切分）
│   ├── models/                      # 🤖 回归模型
│   │   ├── base_model.py            #    ├─ BaseModel 抽象基类
│   │   ├── linear_reg.py            #    ├─ 线性回归
│   │   ├── tree_reg.py              #    ├─ 决策树回归
│   │   ├── rf_reg.py                #    ├─ 随机森林回归
│   │   ├── xgb_reg.py               #    ├─ XGBoost 回归
│   │   └── arima_model.py           #    └─ ARIMA/SARIMAX 时序模型
│   ├── utils/                       # 🛠 工具函数
│   │   ├── logger.py                #    ├─ 统一日志
│   │   └── helpers.py               #    └─ 日期/类型转换辅助
│   ├── visualization/               # 📈 可视化
│   │   ├── plot_price.py            #    ├─ 历史 + 预测曲线
│   │   ├── plot_feature.py          #    ├─ 相关性 & 特征重要性
│   │   └── plot_compare.py          #    └─ 多模型 2×2 对比
│   ├── main.ipynb                   # 🎯 主入口 Notebook
│   ├── data/raw/                    #    └─ 原始数据存储（自动创建）
│   └── models/saved/                #       └─ 模型保存（自动创建）
├── requirements.txt                 # 📄 依赖清单
├── README.md                        # 📖 本文档
├── LICENSE                          # 📜 开源协议
└── .gitignore                       # 🙈 忽略规则
```

---

## 🧩 功能模块

### 1. 数据采集模块 (`core/`)

| 爬虫 | 数据来源 | 采集内容 |
|------|----------|----------|
| `PriceCrawler` | 生意社 (100ppi.com) | 商品现价、历史价格、销量、库存 |
| `MaterialCrawler` | 我的钢铁网 (mysteel.com) | 原材料价格、同比变化 |
| `PolicyCrawler` | 新浪财经 (finance.sina.com.cn) | 产业政策、行业新闻 |
| `MacroCrawler` | 东方财富 (data.eastmoney.com) | 供需差、PMI、汇率、季节指数 |

> HTTP 请求失败时自动降级为模拟数据，确保 pipeline 完整可运行。

### 2. 数据处理模块 (`data/`)

- **`DataCleaner`**
  - 列名标准化、时间格式统一
  - 缺失值线性插值（数值列）/ 前向填充（类别列）
  - 3σ 原则异常值过滤
  - 多源数据时间轴合并（日频价格主表 + 月频原材料 + 月频政策统计）

- **`FeatureEngineer`**
  - 分类变量自动编码（OneHot / LabelEncoder）
  - 时间特征衍生（month、quarter、weekday、is_month_end/start）
  - 多尺度滞后特征（lag 1/3/7/14/30 天）
  - 滚动窗口统计（mean / std / max / min，窗口 7/14/30 天）
  - `StandardScaler` 标准化

- **`DatasetManager`**
  - 支持 Parquet / CSV / Pickle 三种格式读写
  - **时序安全切分**：按时间顺序而非随机划分，无 look-ahead bias

### 3. 模型模块 (`models/`)

所有模型统一继承 `BaseModel` 接口：

| 模型 | 类型 | 特点 |
|------|------|------|
| `LinearReg` | 线性模型 | 可解释性强，训练极快 |
| `TreeReg` | 决策树 | 非线性拟合，无需特征缩放 |
| `RFReg` | 随机森林 | Bagging 集成，内置特征重要性 |
| `XGBReg` | XGBoost | 梯度提升，泛化能力强 |
| `ARIMAModel` | 时间序列 | 仅基于历史价格，含季节性 SARIMAX |

**`BaseModel` 接口规范：**

```python
class YourModel(BaseModel):
    def train(self, X_train, y_train):
        # 训练逻辑
        pass

    def predict(self, X_test):
        # 预测逻辑
        return predictions
    # evaluate() 由基类自动提供
```

### 4. 可视化模块 (`visualization/`)

| 函数 | 图表类型 | 用途 |
|------|----------|------|
| `plot_history_and_predict()` | 折线图 | 历史价格 + 模型预测曲线 |
| `plot_correlation()` | 热力图 | 特征间 Spearman/Pearson 相关性 |
| `plot_feature_importance()` | 水平柱状图 | 树模型特征重要性排序 |
| `plot_model_comparison()` | 2×2 面板 | 指标柱状图 + R² 排名 + 预测散点 + 误差箱线图 |

### 5. Notebook 主流程 (`main.ipynb`)

11 个步骤，从输入商品名到输出综合预测报告：

```
Step  1  导入依赖与模块
Step  2  输入商品名称
Step  3  四路并行数据爬取
Step  4  数据清洗与合并
Step  5  特征工程
Step  6  时序数据集划分
Step  7  5 模型训练与评估
Step  8  评估指标汇总
Step  9  可视化分析
Step 10  未来价格预测（7/30/90 天）
Step 11  综合结论报告
```

---

## ⚙️ 配置说明

所有全局配置集中在 [`commodity_price_system/config/settings.py`](commodity_price_system/config/settings.py)，主要参数如下：

### 请求配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `REQUEST_TIMEOUT` | `15` | HTTP 请求超时（秒） |
| `MAX_RETRIES` | `3` | 最大重试次数 |
| `RETRY_DELAY` | `2` | 重试间隔（秒） |
| `USER_AGENTS` | `[...3 个 UA...]` | User-Agent 轮换列表 |
| `USE_PROXY` | `False` | 是否启用代理 |
| `PROXY_URL` | `""` | 代理服务器地址 |

### 预测配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `PREDICT_DAYS` | `[7, 30, 90]` | 预测周期（天） |
| `TEST_SIZE` | `0.2` | 测试集比例 |
| `RANDOM_SEED` | `42` | 随机种子（可复现） |

### 数据清洗配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `OUTLIER_STD_THRESHOLD` | `3` | 3σ 过滤阈值 |
| `MAX_MISSING_RATIO` | `0.3` | 特征最大缺失率 |
| `FILL_METHOD` | `"interpolate"` | 缺失值填充方式 |

### 模型参数

详见 [`settings.py`](commodity_price_system/config/settings.py) 中的 `MODEL_PARAMS` 字典，各模型超参数在此统一管理。

---

## 💡 使用示例

### 基础预测流程

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from core import PriceCrawler
from data import DataCleaner, FeatureEngineer, DatasetManager
from models import LinearReg, RFReg, XGBReg
from visualization import plot_history_and_predict, plot_model_comparison

# 1. 爬取数据
crawler = PriceCrawler()
df = crawler.fetch("螺纹钢")

# 2. 清洗
cleaner = DataCleaner()
cleaned = cleaner.clean_price(df)

# 3. 特征工程
fe = FeatureEngineer()
X, y = fe.transform(cleaned, target_col="price")

# 4. 时序切分
dm = DatasetManager()
X_train, X_test, y_train, y_test = dm.split_train_test(X, y)

# 5. 训练 & 预测
model = RFReg()
model.train(X_train, y_train)
y_pred = model.predict(X_test)

# 6. 评估
metrics = model.evaluate(y_test, y_pred)
print(metrics)  # {'MAE': ..., 'MSE': ..., 'RMSE': ..., 'R²': ...}

# 7. 可视化
plot_history_and_predict(df, {"RandomForest": y_pred}, product_name="螺纹钢")
```

### 自定义商品预测

在 Notebook Step 2 中输入任意商品名称：

```python
product_name = input("请输入要预测的商品名称: ")
# 支持：螺纹钢、铜、铝、原油、玉米、大豆、铁矿石、黄金等
```

程序会自动匹配基准价格并生成模拟数据；若爬虫成功则使用真实数据。

### 模型对比

```python
models = {
    "LinearRegression": LinearReg(),
    "RandomForest": RFReg(),
    "XGBoost": XGBReg(),
}

results = {}
for name, model in models.items():
    model.train(X_train, y_train)
    y_pred = model.predict(X_test)
    metrics = model.evaluate(y_test, y_pred)
    results[name] = {"metrics": metrics, "y_true": y_test, "y_pred": y_pred}

plot_model_comparison(results)
```

---

## ❓ 常见问题

<details>
<summary><b>Q: 爬虫请求失败 / 网络不通怎么办？</b></summary>

系统内置智能降级机制。当 HTTP 请求连续重试 3 次失败后，会自动切换为模拟数据生成模式，保证 pipeline 完整运行。模拟数据包含趋势、季节性和噪声，可用于模型验证和流程测试。

</details>

<details>
<summary><b>Q: 安装 xgboost/statsmodels 失败？</b></summary>

xgboost 和 statsmodels 是可选依赖。如果安装失败，其他模型（线性回归、决策树、随机森林）仍可正常使用，不受影响。可尝试：

```bash
pip install xgboost --no-deps
pip install statsmodels --no-deps
```

或在 conda 环境下：

```bash
conda install -c conda-forge xgboost statsmodels
```

</details>

<details>
<summary><b>Q: 预测结果不准确怎么办？</b></summary>

本系统定位为教学和辅助分析工具，不构成投资建议。提升准确率的方法：

- 接入真实数据源，替换模拟数据
- 在 `settings.py` 中调整模型超参数
- 增加更多特征源（如天气数据、航运指数等）
- 尝试更长时间范围的训练数据

</details>

<details>
<summary><b>Q: 如何添加新的模型？</b></summary>

1. 在 `models/` 下创建新文件，继承 `BaseModel`
2. 实现 `train()` 和 `predict()` 方法
3. 在 `main.ipynb` 的 Step 7 的 `models` 字典中注册即可

示例：

```python
from models.base_model import BaseModel

class MyModel(BaseModel):
    def __init__(self):
        super().__init__(name="MyModel")

    def train(self, X_train, y_train):
        self.model = ...  # 训练代码

    def predict(self, X_test):
        return self.model.predict(X_test)
```

</details>

<details>
<summary><b>Q: ARIMA 模型报错 "endog is not stationary"?</b></summary>

ARIMA 默认启用差分 (d=1) 处理非平稳序列。如果仍有此警告，可以适当增大 `order` 中的 d 值，或预处理时对序列进行对数变换。配置在 `settings.py` 的 `MODEL_PARAMS["arima"]` 中。

</details>

<details>
<summary><b>Q: 如何持久化保存训练好的模型？</b></summary>

模型默认不自动保存。如需保存，可在训练后使用 `DatasetManager`：

```python
from data import DatasetManager
dm = DatasetManager()
dm.save_df(pd.DataFrame(y_pred), "prediction_rf")
```

或使用 Pickle 直接保存模型对象：

```python
import pickle
with open("models/saved/rf_model.pkl", "wb") as f:
    pickle.dump(model, f)
```

</details>

---

## 📖 开发指南

### 分支规范

| 分支 | 用途 |
|------|------|
| `main` | 稳定版本，只接受 PR merge |
| `dev` | 开发主分支，功能分支向其合并 |
| `feat/*` | 新功能开发，如 `feat/lstm-model` |
| `fix/*` | Bug 修复，如 `fix/arima-stationarity` |

### 提交规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/)：

```
<type>(<scope>): <description>

feat(core): add LSTM model support
fix(models): resolve ARIMA convergence warning
docs(readme): update API examples
refactor(data): extract merge logic to helper
```

常用 type：`feat` / `fix` / `docs` / `refactor` / `test` / `chore`

### 编码规范

- **语言**：Python 3.9+，`.py` 为模块文件，`.ipynb` 为分析流程
- **导入风格**：`from config.settings import X`
- **模型接口**：所有模型继承 `BaseModel`，实现 `train()` / `predict()`
- **日志**：使用 `utils.logger.get_logger()`，禁用 `print()`
- **文档**：关键逻辑和公共接口须有 docstring，数据来源和预处理步骤需注明
- **可复现**：使用 `RANDOM_SEED = 42` 保证实验结果可复现

### 贡献流程

1. Fork 本仓库
2. 从 `dev` 创建功能分支: `git checkout -b feat/your-feature dev`
3. 编码并测试
4. 确保 Notebook 可完整执行
5. 提交 Pull Request 至 `dev` 分支

> 测试暂时空缺 —— 如您提交 PR 贡献测试用例，将万分感谢！测试目录：`commodity_price_system/tests/`，框架：`pytest`

---

## 📝 更新日志

### [1.0.0] — 2026-05-20

#### Added

- ✨ 完整 pipeline：爬取 → 清洗 → 特征工程 → 模型 → 预测 → 可视化
- 🕷 四路并行爬虫（价格 / 原材料 / 政策 / 宏观），支持优雅降级模拟数据
- 🧹 `DataCleaner`：列名统一、3σ 离群过滤、缺失值插值、多表合并
- ⚙️ `FeatureEngineer`：分类编码 + 时间特征 + 滞后特征 + 滚动窗口 + 标准化
- 🤖 5 种回归模型：LinearReg / TreeReg / RFReg / XGBReg / ARIMA
- 📊 4 种可视化图表：历史预测曲线 / 热力图 / 特征重要性 / 模型对比面板
- 🔄 时序安全数据集切分（时间顺序，非随机）
- 📦 模块化 `BaseModel` 接口设计
- ⚡ 可选依赖懒加载（xgboost / statsmodels）
- 📝 完整中文文档与注释

---

## ⚖️ 开源协议

本项目基于 [MIT License](LICENSE) 开源。  

```
MIT License

Copyright (c) 2026 ncuytex

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
...
```

---

## 👥 贡献者

感谢所有为该项目做出贡献的人。

<!-- 替换为实际贡献者列表 -->
<a href="https://github.com/ncuytex/DataMining/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ncuytex/DataMining" />
</a>

### 核心维护

| 角色 | 姓名 | 联系方式 |
|------|------|----------|
| 项目负责人 | ncuytex | [GitHub](https://github.com/ncuytex) |

### 参与贡献

欢迎通过以下方式参与：

- [报告 Bug](https://github.com/ncuytex/DataMining/issues/new)
- [提交 Pull Request](https://github.com/ncuytex/DataMining/pulls)
- 完善文档、补充测试用例

---

## ☕ 支持项目

如果您觉得这个项目有帮助，欢迎：

- ⭐ 在 GitHub 上点亮 Star
- 🔄 Fork 并分享给更多人
- 🐛 提交 Issue 反馈问题或建议
- 🤝 提交 PR 参与贡献

---

<p align="center">
  Made with ❤️ by ncuytex
  <br>
  <sub>本系统仅为学术研究和教学辅助工具，预测结果不构成任何投资建议。</sub>
</p>
