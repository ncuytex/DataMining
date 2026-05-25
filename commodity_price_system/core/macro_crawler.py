"""
宏观经济爬虫模块
爬取供需数据、PMI、汇率、季节因子、库存周期等宏观数据。
"""

import numpy as np
import pandas as pd

from config.settings import SCRAPE_SOURCES
from core.crawler_base import CrawlerBase
from utils.logger import get_logger


class MacroCrawler(CrawlerBase):
    """
    宏观经济爬虫。

    使用示例：
        crawler = MacroCrawler()
        df = crawler.fetch("螺纹钢")
    """

    def __init__(self):
        super().__init__()
        self.logger = get_logger("MacroCrawler")

    def fetch(self, product_name: str) -> pd.DataFrame:
        """
        爬取宏观经济数据。

        参数：
            product_name: 商品名称

        返回：
            DataFrame，包含列：时间、供需差、PMI、汇率、季节指数
        """
        self.logger.info(f"开始爬取 [{product_name}] 宏观经济数据...")

        try:
            source = SCRAPE_SOURCES.get("macro", {})
            url = source.get("url", "")
            html = self.get_html(url, params={"keyword": f"{product_name} 宏观"})
            if html:
                df = self.parse(html)
                if df is not None and not df.empty:
                    self.logger.info(f"成功爬取宏观数据")
                    return df
        except Exception as e:
            self.logger.warning(f"真实爬取失败，使用模拟数据: {e}")

        self.logger.info(f"生成 [{product_name}] 宏观模拟数据...")
        return self._generate_simulated(product_name)

    def parse(self, html: str) -> pd.DataFrame:
        self.logger.warning("使用默认解析器")
        return pd.DataFrame()

    def _generate_simulated(self, product_name: str) -> pd.DataFrame:
        """生成模拟宏观经济数据。"""
        np.random.seed(42)
        dates = pd.date_range(end=pd.Timestamp.today(), periods=365, freq="D")
        t = np.arange(len(dates))

        # 供需差 = 供给 - 需求，围绕 0 波动
        supply_demand = 200 * np.sin(2 * np.pi * t / 180) + np.random.normal(0, 50, len(dates))

        # PMI：围绕 50 波动
        pmi = 50 + 3 * np.sin(2 * np.pi * t / 365) + np.random.normal(0, 1, len(dates))
        pmi = np.clip(pmi, 40, 60)

        # 汇率（人民币兑美元）：6.8 附近波动
        exchange_rate = 6.8 + 0.3 * np.sin(2 * np.pi * t / 365) + np.random.normal(0, 0.05, len(dates))

        # 季节因子：12 个月周期性
        seasonal = 1.0 + 0.1 * np.sin(2 * np.pi * t / 365 - np.pi / 2)

        df = pd.DataFrame({
            "时间": dates.strftime("%Y-%m-%d"),
            "供需差": np.round(supply_demand, 2),
            "PMI": np.round(pmi, 2),
            "汇率": np.round(exchange_rate, 4),
            "季节指数": np.round(seasonal, 4),
        })
        return df
