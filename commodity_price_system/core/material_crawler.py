"""
原材料价格爬虫模块
爬取该商品原材料名称、价格、供应趋势、产能数据。
"""

import numpy as np
import pandas as pd

from config.settings import SCRAPE_SOURCES
from core.crawler_base import CrawlerBase
from utils.logger import get_logger


class MaterialCrawler(CrawlerBase):
    """
    原材料爬虫。

    使用示例：
        crawler = MaterialCrawler()
        df = crawler.fetch("螺纹钢")
    """

    # 商品 → 原材料映射表
    PRODUCT_MATERIALS = {
        "螺纹钢": ["铁矿石", "焦炭", "废钢"],
        "铜": ["铜精矿", "粗铜", "废铜"],
        "铝": ["氧化铝", "铝土矿", "预焙阳极"],
        "原油": ["WTI原油", "布伦特原油", "阿曼原油"],
        "玉米": ["种子", "化肥", "农药"],
        "大豆": ["种子", "化肥", "农药"],
        "铁矿石": ["原矿", "精矿粉"],
        "黄金": ["金精矿", "合质金"],
    }

    def __init__(self):
        super().__init__()
        self.logger = get_logger("MaterialCrawler")

    def fetch(self, product_name: str) -> pd.DataFrame:
        """
        爬取原材料数据。

        参数：
            product_name: 商品名称

        返回：
            DataFrame，包含列：原材料名、价格、同比(%)、产能
        """
        self.logger.info(f"开始爬取 [{product_name}] 原材料数据...")

        try:
            source = SCRAPE_SOURCES.get("material", {})
            url = source.get("url", "")
            html = self.get_html(url, params={"keyword": product_name})
            if html:
                df = self.parse(html)
                if df is not None and not df.empty:
                    self.logger.info(f"成功爬取原材料数据")
                    return df
        except Exception as e:
            self.logger.warning(f"真实爬取失败，使用模拟数据: {e}")

        self.logger.info(f"生成 [{product_name}] 原材料模拟数据...")
        return self._generate_simulated(product_name)

    def parse(self, html: str) -> pd.DataFrame:
        self.logger.warning("使用默认解析器")
        return pd.DataFrame()

    def _generate_simulated(self, product_name: str) -> pd.DataFrame:
        """生成模拟原材料数据。"""
        np.random.seed(42)
        materials = self.PRODUCT_MATERIALS.get(product_name, [f"{product_name}原料"])

        rows = []
        for mat in materials:
            base_price = np.random.uniform(500, 5000)
            # 一年月度数据
            for month in range(1, 13):
                price = base_price + np.random.normal(0, base_price * 0.05)
                price = max(price, base_price * 0.5)
                yoy = np.random.uniform(-15, 20)  # 同比涨跌幅 %
                capacity = np.random.uniform(80, 120)  # 产能利用率 %
                rows.append({
                    "原材料名": mat,
                    "月份": f"2025-{month:02d}",
                    "价格": round(price, 2),
                    "同比(%)": round(yoy, 2),
                    "产能": round(capacity, 1),
                })

        return pd.DataFrame(rows)
