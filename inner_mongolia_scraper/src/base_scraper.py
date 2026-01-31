"""
基础采集器类
Base Scraper Class for all platforms
"""

import time
import random
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Optional, Callable
import requests
from fake_useragent import UserAgent

try:
    from .config import SCRAPING_CONFIG, DATA_FIELDS
except ImportError:
    from config import SCRAPING_CONFIG, DATA_FIELDS


class BaseScraper(ABC):
    """所有平台采集器的基类"""

    def __init__(self, platform_name: str):
        self.platform_name = platform_name
        self.session = requests.Session()
        self.ua = UserAgent()
        self.collected_data: List[Dict] = []
        self.current_page = 0
        self.current_keyword = ""
        self.current_url = ""
        self.is_running = False
        self.status_callback: Optional[Callable] = None

        # 配置
        self.request_delay = SCRAPING_CONFIG["request_delay"]
        self.max_retries = SCRAPING_CONFIG["max_retries"]
        self.timeout = SCRAPING_CONFIG["timeout"]

    def set_status_callback(self, callback: Callable):
        """设置状态更新回调函数"""
        self.status_callback = callback

    def update_status(self, message: str, url: str = ""):
        """更新状态信息"""
        self.current_url = url
        if self.status_callback:
            self.status_callback(self.platform_name, message, url)

    def get_headers(self) -> Dict[str, str]:
        """获取请求头"""
        return {
            "User-Agent": self.ua.random,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
        }

    def make_request(self, url: str, params: Dict = None) -> Optional[requests.Response]:
        """发起HTTP请求，带重试机制"""
        self.update_status(f"正在请求: {url[:50]}...", url)

        for attempt in range(self.max_retries):
            try:
                response = self.session.get(
                    url,
                    params=params,
                    headers=self.get_headers(),
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response
            except requests.RequestException as e:
                self.update_status(f"请求失败 (尝试 {attempt + 1}/{self.max_retries}): {str(e)}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.request_delay * (attempt + 1))
        return None

    def delay(self):
        """随机延迟，避免被封禁"""
        delay_time = self.request_delay + random.uniform(0.5, 1.5)
        time.sleep(delay_time)

    def create_data_record(
        self,
        keyword: str,
        title: str,
        content: str,
        author: str,
        publish_time: str,
        url: str,
        likes: int = 0,
        comments: int = 0,
        shares: int = 0
    ) -> Dict:
        """创建标准数据记录"""
        return {
            "platform": self.platform_name,
            "keyword": keyword,
            "title": title,
            "content": content,
            "author": author,
            "publish_time": publish_time,
            "url": url,
            "likes": likes,
            "comments": comments,
            "shares": shares,
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

    @abstractmethod
    def search(self, keyword: str, start_date: str, end_date: str, max_pages: int) -> List[Dict]:
        """搜索并采集数据 - 子类必须实现"""
        pass

    @abstractmethod
    def parse_page(self, html: str, keyword: str) -> List[Dict]:
        """解析页面内容 - 子类必须实现"""
        pass

    def scrape(
        self,
        keywords: List[str],
        start_date: str,
        end_date: str,
        max_pages: int = 10,
        progress_callback: Optional[Callable] = None
    ) -> List[Dict]:
        """执行采集任务"""
        self.is_running = True
        self.collected_data = []
        total_keywords = len(keywords)

        for idx, keyword in enumerate(keywords):
            if not self.is_running:
                break

            self.current_keyword = keyword
            self.update_status(f"正在搜索关键词: {keyword}")

            try:
                data = self.search(keyword, start_date, end_date, max_pages)
                self.collected_data.extend(data)
            except Exception as e:
                self.update_status(f"采集关键词 '{keyword}' 时出错: {str(e)}")

            # 更新进度
            if progress_callback:
                progress = (idx + 1) / total_keywords
                progress_callback(self.platform_name, progress, len(self.collected_data))

            self.delay()

        self.is_running = False
        return self.collected_data

    def stop(self):
        """停止采集"""
        self.is_running = False
        self.update_status("采集已停止")
