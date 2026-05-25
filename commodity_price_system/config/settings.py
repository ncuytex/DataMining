"""
全局配置模块
存放所有全局常量，避免硬编码。
其他模块通过 from config.settings import xxx 读取配置。
"""

import os
from pathlib import Path

# ── 项目根路径 ──────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ── 请求配置 ────────────────────────────────────────────────
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
]

REQUEST_TIMEOUT = 15          # 请求超时（秒）
MAX_RETRIES = 3               # 最大重试次数
RETRY_DELAY = 2               # 重试间隔（秒）
USE_PROXY = False             # 是否使用代理
PROXY_URL = ""                # 代理地址

# ── 爬取来源配置 ────────────────────────────────────────────
SCRAPE_SOURCES = {
    "price": {
        "name": "生意社",
        "url": "https://www.100ppi.com/",
        "search_url": "https://www.100ppi.com/search/",
    },
    "material": {
        "name": "我的钢铁网",
        "url": "https://www.mysteel.com/",
    },
    "policy": {
        "name": "新浪财经",
        "url": "https://finance.sina.com.cn/",
    },
    "macro": {
        "name": "东方财富",
        "url": "https://data.eastmoney.com/",
    },
}

# ── 预测配置 ────────────────────────────────────────────────
PREDICT_DAYS = [7, 30, 90]  # 预测周期（天）
TEST_SIZE = 0.2              # 测试集比例
RANDOM_SEED = 42             # 随机种子（保证可复现）

# ── 路径配置 ────────────────────────────────────────────────
DATA_DIR = PROJECT_ROOT / "data"
DATA_SAVE_PATH = DATA_DIR / "raw"
MODEL_SAVE_PATH = PROJECT_ROOT / "models" / "saved"
CACHE_DIR = PROJECT_ROOT / "cache"

# 自动创建目录
for _dir in [DATA_SAVE_PATH, MODEL_SAVE_PATH, CACHE_DIR]:
    _dir.mkdir(parents=True, exist_ok=True)

# ── 数据清洗配置 ────────────────────────────────────────────
OUTLIER_STD_THRESHOLD = 3    # 3σ 异常过滤阈值
MAX_MISSING_RATIO = 0.3      # 特征缺失率超过此值则丢弃
FILL_METHOD = "interpolate"  # 缺失值填充方式

# ── 模型配置 ────────────────────────────────────────────────
MODEL_PARAMS = {
    "linear_reg": {},
    "tree_reg": {
        "max_depth": 10,
        "min_samples_split": 5,
        "random_state": RANDOM_SEED,
    },
    "rf_reg": {
        "n_estimators": 200,
        "max_depth": 12,
        "min_samples_split": 5,
        "random_state": RANDOM_SEED,
        "n_jobs": -1,
    },
    "xgb_reg": {
        "n_estimators": 200,
        "max_depth": 8,
        "learning_rate": 0.08,
        "random_state": RANDOM_SEED,
        "verbosity": 0,
    },
    "arima": {
        "order": (2, 1, 2),
        "seasonal_order": (1, 1, 1, 12),
    },
}
