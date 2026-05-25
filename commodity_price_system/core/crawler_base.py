"""
爬虫基类模块
封装所有爬虫共用逻辑（统一请求、异常处理、代理、日志），子类继承即可。
"""

import random
import time
from typing import Optional

import requests
from bs4 import BeautifulSoup

from config.settings import (
    USER_AGENTS,
    REQUEST_TIMEOUT,
    MAX_RETRIES,
    RETRY_DELAY,
    USE_PROXY,
    PROXY_URL,
)
from utils.logger import get_logger


class CrawlerBase:
    """
    爬虫基类，所有具体爬虫需继承此类。

    使用示例：
        class MyCrawler(CrawlerBase):
            def fetch(self, product_name):
                html = self.get_html("https://example.com")
                return self.parse(html)
    """

    def __init__(self):
        """初始化 session、请求头、超时配置。"""
        self.logger = get_logger(self.__class__.__name__)
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": self._random_agent()})
        self.timeout = REQUEST_TIMEOUT

    def _random_agent(self) -> str:
        """随机选择一个 User-Agent。"""
        return random.choice(USER_AGENTS)

    def _rotate_agent(self):
        """轮换 User-Agent。"""
        self.session.headers.update({"User-Agent": self._random_agent()})

    def get_html(self, url: str, params: Optional[dict] = None) -> Optional[str]:
        """
        通用 GET 请求，带重试和异常捕获。

        参数：
            url: 目标 URL
            params: 查询参数字典

        返回：
            成功返回 HTML 文本，失败返回 None
        """
        proxies = {"http": PROXY_URL, "https": PROXY_URL} if USE_PROXY else None

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                self.logger.info(f"请求 [{attempt}/{MAX_RETRIES}]: {url}")
                resp = self.session.get(
                    url, params=params, timeout=self.timeout, proxies=proxies
                )
                resp.raise_for_status()
                resp.encoding = resp.apparent_encoding  # 自动检测编码
                self.logger.info(f"响应成功: {resp.status_code}")
                return resp.text

            except requests.exceptions.Timeout:
                self.logger.warning(f"超时 (attempt {attempt}): {url}")
                self._rotate_agent()

            except requests.exceptions.ConnectionError as e:
                self.logger.warning(f"连接失败 (attempt {attempt}): {e}")
                self._rotate_agent()

            except requests.exceptions.HTTPError as e:
                self.logger.warning(f"HTTP 错误 (attempt {attempt}): {e}")
                # 4xx 错误不重试
                if resp is not None and 400 <= resp.status_code < 500:
                    return None

            except Exception as e:
                self.logger.error(f"未知错误 (attempt {attempt}): {e}")

            if attempt < MAX_RETRIES:
                time.sleep(RETRY_DELAY)

        self.logger.error(f"请求失败，已重试 {MAX_RETRIES} 次: {url}")
        return None

    def parse(self, html: str):
        """
        解析 HTML 的模板方法，子类重写此方法实现具体解析逻辑。

        参数：
            html: HTML 文本

        返回：
            解析后的数据，格式由子类决定
        """
        raise NotImplementedError("子类必须实现 parse 方法")
