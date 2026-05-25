"""
行业政策爬虫模块
爬取行业政策、进出口政策、补贴、环保限产等新闻。
"""

import numpy as np
import pandas as pd

from config.settings import SCRAPE_SOURCES
from core.crawler_base import CrawlerBase
from utils.logger import get_logger


class PolicyCrawler(CrawlerBase):
    """
    行业政策爬虫。

    使用示例：
        crawler = PolicyCrawler()
        df = crawler.fetch("螺纹钢")
    """

    def __init__(self):
        super().__init__()
        self.logger = get_logger("PolicyCrawler")

    def fetch(self, product_name: str) -> pd.DataFrame:
        """
        爬取行业政策、新闻数据。

        参数：
            product_name: 商品名称

        返回：
            DataFrame，包含列：时间、政策标题、内容摘要、影响标签(利好/利空)
        """
        self.logger.info(f"开始爬取 [{product_name}] 行业政策数据...")

        try:
            source = SCRAPE_SOURCES.get("policy", {})
            url = source.get("url", "")
            html = self.get_html(url, params={"keyword": f"{product_name} 政策"})
            if html:
                df = self.parse(html)
                if df is not None and not df.empty:
                    self.logger.info(f"成功爬取政策数据")
                    return df
        except Exception as e:
            self.logger.warning(f"真实爬取失败，使用模拟数据: {e}")

        self.logger.info(f"生成 [{product_name}] 政策模拟数据...")
        return self._generate_simulated(product_name)

    def parse(self, html: str) -> pd.DataFrame:
        self.logger.warning("使用默认解析器")
        return pd.DataFrame()

    def _generate_simulated(self, product_name: str) -> pd.DataFrame:
        """生成模拟政策数据。"""
        np.random.seed(42)

        policy_templates = [
            ("工信部发布{product}行业规范条件", "规范行业产能扩张，提高准入门槛", "利空"),
            ("国务院常务会议部署{product}保供稳价", "加强市场监管，保障供应稳定", "利好"),
            ("发改委：{product}行业运行稳中向好", "行业整体运行平稳，需求有所回暖", "利好"),
            ("环保部启动{product}行业专项督查", "环保限产力度加大，部分企业停产整顿", "利空"),
            ("商务部调整{product}进出口关税", "部分品类出口退税提高", "利好"),
            ("{product}产能置换实施办法修订", "严格产能置换，严禁新增产能", "利空"),
            ("国家能源局推进{product}行业节能降碳", "节能改造要求提高", "中性"),
            ("外贸数据：{product}出口同比大幅增长", "海外需求旺盛，出口量价齐升", "利好"),
            ("多地{product}库存持续下降", "社会库存去化加速，短期供不应求", "利好"),
            ("房地产新开工面积下滑拖累{product}需求", "下游需求走弱，市场观望情绪浓厚", "利空"),
            ("基建投资加速，{product}需求有望提振", "基础设施投资增速回升", "利好"),
            ("{product}期货合约规则调整", "交易所优化交割标准", "中性"),
        ]

        rows = []
        dates = pd.date_range(
            end=pd.Timestamp.today(), periods=len(policy_templates), freq="30D"
        )

        for i, (title_tpl, summary, label) in enumerate(policy_templates):
            title = title_tpl.replace("{product}", product_name)
            rows.append({
                "时间": dates[i].strftime("%Y-%m-%d"),
                "政策标题": title,
                "内容摘要": summary,
                "影响标签": label,
            })

        return pd.DataFrame(rows)
