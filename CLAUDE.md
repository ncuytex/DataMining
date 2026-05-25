# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Commodity price prediction system with an end-to-end pipeline: crawling, data cleaning, feature engineering, multiple regression models, evaluation, and visualization. The main entry point is `commodity_price_system/main.ipynb`.

## Run

- **Open/run the notebook**: `jupyter notebook commodity_price_system/main.ipynb` or open in VS Code
- **Run as script** (no notebook server): `jupyter nbconvert --to notebook --execute commodity_price_system/main.ipynb`
- **Dependencies**: install with `pip install pandas numpy scikit-learn matplotlib seaborn requests beautifulsoup4 xgboost statsmodels pyarrow`
- **No tests exist yet** — if adding tests, place them in `commodity_price_system/tests/` and use `pytest`

## Architecture

```
commodity_price_system/
├── config/settings.py        — Global constants (URLs, params, paths)
├── core/                     — Web crawlers (hierarchical, simulated fallback)
│   ├── crawler_base.py       — CrawlerBase (requests session, retry, UA rotation)
│   ├── price_crawler.py      — PriceCrawler
│   ├── material_crawler.py   — MaterialCrawler
│   ├── policy_crawler.py     — PolicyCrawler
│   └── macro_crawler.py      — MacroCrawler
├── data/                     — Data processing pipeline
│   ├── cleaner.py            — DataCleaner (dedup, 3-sigma outlier, merge)
│   ├── feature_engineer.py   — FeatureEngineer (encoding, lags, rolling windows, scaling)
│   └── dataset.py            — DatasetManager (load/save, time-aware split)
├── models/                   — Regression models (all share BaseModel interface)
│   ├── base_model.py         — BaseModel (abstract: train/predict/evaluate)
│   ├── linear_reg.py         — LinearReg (sklearn)
│   ├── tree_reg.py           — TreeReg (sklearn DecisionTree)
│   ├── rf_reg.py             — RFReg (sklearn RandomForest + feature importance)
│   ├── xgb_reg.py            — XGBReg (xgboost, lazy import)
│   └── arima_model.py        — ARIMAModel (statsmodels SARIMAX/ARIMA)
├── utils/                    — Helpers
│   ├── logger.py             — get_logger()
│   └── helpers.py            — date helper, safe_float/safe_int
├── visualization/            — Plotting functions (no classes)
│   ├── plot_price.py         — History + forecast line chart
│   ├── plot_feature.py       — Correlation heatmap, feature importance
│   └── plot_compare.py       — Multi-model comparison panel (2x2)
└── main.ipynb                — Orchestrates the full pipeline (11 steps)

## Key Design Decisions

- **Crawlers simulate data when HTTP fails** — the pipeline runs offline out of the box; no real API keys needed
- **Time-aware train/test split** — `DatasetManager` respects temporal order (no random shuffle) to avoid look-ahead bias
- **ARIMA ignores X features** — it models only the target series, with SARIMAX → ARIMA fallback
- **xgboost and statsmodels are lazy-imported** — optional dependencies, error at train time if missing
- **Dirs created on import** — `settings.py` auto-creates `data/raw/`, `models/saved/`, `cache/` when imported

## Conventions

- Python primary language; `.py` for reusable modules, `.ipynb` for analysis
- Use `from config.settings import X` to read configuration
- All sklearn models share `BaseModel` interface — new models should extend it
- Document dataset sources and preprocessing steps
- Include reproducibility notes (random seeds, library versions)
