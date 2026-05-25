"""
商品价格爬虫模块
输入商品名，爬取现价、历史价格（至少 1 年）、销量、库存。
优先尝试真实网站，失败时使用模拟数据保证流程完整。
"""

import numpy as np
import pandas as pd

from config.settings import SCRAPE_SOURCES
from core.crawler_base import CrawlerBase
from utils.logger import get_logger


class PriceCrawler(CrawlerBase):
    """
    商品价格爬虫。

    使用示例：
        crawler = PriceCrawler()
        df = crawler.fetch("螺纹钢")
        print(df.head())
    """

    def __init__(self):
        super().__init__()
        self.logger = get_logger("PriceCrawler")

    def fetch(self, product_name: str) -> pd.DataFrame:
        """
        爬取商品价格、销量、库存数据。

        参数：
            product_name: 商品名称，如 "螺纹钢"、"铜"

        返回：
            DataFrame，包含列：时间、价格、销量、库存
        """
        self.logger.info(f"开始爬取商品 [{product_name}] 价格数据...")

        # 尝试真实爬取
        try:
            source = SCRAPE_SOURCES.get("price", {})
            search_url = source.get("search_url", "")
            html = self.get_html(search_url, params={"q": product_name})
            if html:
                df = self.parse(html)
                if df is not None and not df.empty:
                    self.logger.info(f"成功爬取 {len(df)} 条价格记录")
                    return df
        except Exception as e:
            self.logger.warning(f"真实爬取失败，使用模拟数据: {e}")

        # 生成模拟数据（保证流程可运行）
        self.logger.info(f"生成商品 [{product_name}] 模拟价格数据...")
        return self._generate_simulated(product_name)

    def parse(self, html: str) -> pd.DataFrame:
        """
        解析价格页面 HTML，提取表格数据。
        子类可重写以适应不同网站结构。

        参数：
            html: HTML 文本

        返回：
            解析后的 DataFrame
        """
        # 占位解析逻辑
        self.logger.warning("使用默认解析器，返回空数据")
        return pd.DataFrame()

    def _generate_simulated(self, product_name: str) -> pd.DataFrame:
        """
        生成模拟价格数据用于演示。

        参数：
            product_name: 商品名称

        返回：
            包含一年日频数据的 DataFrame
        """
        np.random.seed(42)
        dates = pd.date_range(end=pd.Timestamp.today(), periods=365, freq="D")

        # 以 1000 为基准，叠加趋势 + 季节 + 噪声
        base_price = {
            "螺纹钢": 3800, "铜": 68000, "铝": 18500, "原油": 520,
            "玉米": 2400, "大豆": 4500, "铁矿石": 800, "黄金": 450,
        }.get(product_name, 3000)

        t = np.arange(len(dates))
        trend = t * 0.5                      # 长期趋势
        seasonal = 200 * np.sin(2 * np.pi * t / 365 + 0.5)  # 季节波动
        noise = np.random.normal(0, base_price * 0.02, len(dates))
        prices = base_price + trend + seasonal + noise
        prices = np.clip(prices, base_price * 0.5, base_price * 1.5)

        # 销量：与价格负相关，加噪声
        sales = 5000 - (prices - prices.min()) / (prices.max() - prices.min() + 1) * 2000
        sales += np.random.normal(0, 200, len(dates))
        sales = np.clip(sales, 1000, 8000).astype(int)

        # 库存：缓慢变化
        inventory = 10000 + 2000 * np.sin(2 * np.pi * t / 180) + np.random.normal(0, 300, len(dates))
        inventory = np.clip(inventory, 5000, 20000).astype(int)

        df = pd.DataFrame({
            "时间": dates.strftime("%Y-%m-%d"),
            "价格": np.round(prices, 2),
            "销量": sales,
            "库存": inventory,
        })
        return df
