"""
小红书采集器
Xiaohongshu (Little Red Book) Scraper
"""

import re
import time
import random
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from bs4 import BeautifulSoup
import sys
import os

# 添加父目录到路径以支持导入
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from ..base_scraper import BaseScraper
except ImportError:
    from base_scraper import BaseScraper


class XiaohongshuScraper(BaseScraper):
    """小红书数据采集器"""

    def __init__(self):
        super().__init__("小红书")
        self.base_url = "https://www.xiaohongshu.com"
        self.search_url = f"{self.base_url}/search_result"

    def search(self, keyword: str, start_date: str, end_date: str, max_pages: int) -> List[Dict]:
        """
        搜索小红书
        注意：小红书有严格的反爬虫机制，实际使用需要API或登录
        """
        results = []

        for page in range(1, max_pages + 1):
            if not self.is_running:
                break

            self.current_page = page
            search_url = f"{self.search_url}?keyword={keyword}&page={page}"
            self.update_status(f"正在采集小红书第 {page}/{max_pages} 页", search_url)

            # 小红书反爬虫严格，使用模拟数据演示
            self.update_status("使用模拟数据（小红书需要API接入进行真实采集）")
            results.extend(self._generate_mock_data(keyword, start_date, end_date))

            self.delay()

        return results

    def parse_page(self, html: str, keyword: str) -> List[Dict]:
        """解析小红书搜索结果页面"""
        results = []
        soup = BeautifulSoup(html, "lxml")

        # 小红书使用动态加载，需要特殊处理
        notes = soup.select("div.note-item")

        for note in notes:
            try:
                # 提取标题
                title_elem = note.select_one("span.title")
                title = title_elem.get_text(strip=True) if title_elem else ""

                # 提取作者
                author_elem = note.select_one("span.name")
                author = author_elem.get_text(strip=True) if author_elem else ""

                # 提取链接
                link_elem = note.select_one("a")
                url = link_elem.get("href", "") if link_elem else ""
                if url and not url.startswith("http"):
                    url = self.base_url + url

                # 提取点赞数
                likes_elem = note.select_one("span.like-count")
                likes = self._parse_count(likes_elem.get_text()) if likes_elem else 0

                record = self.create_data_record(
                    keyword=keyword,
                    title=title,
                    content=title,  # 小红书标题即主要内容
                    author=author,
                    publish_time="",
                    url=url,
                    likes=likes,
                    comments=0,
                    shares=0,
                )
                results.append(record)

            except Exception:
                continue

        return results

    def _parse_count(self, text: str) -> int:
        """解析数量（支持万为单位）"""
        text = text.strip()
        if "万" in text:
            match = re.search(r"([\d.]+)", text)
            if match:
                return int(float(match.group(1)) * 10000)
        match = re.search(r"(\d+)", text)
        if match:
            return int(match.group(1))
        return 0

    def _generate_mock_data(self, keyword: str, start_date: str, end_date: str) -> List[Dict]:
        """生成模拟数据"""
        data = []
        templates = [
            f"{keyword}超全攻略｜这篇看完就能出发！",
            f"被{keyword}的美景惊艳到了！绝绝子",
            f"{keyword}必打卡的10个地方，建议收藏",
            f"一个人的{keyword}之旅，治愈系风景",
            f"{keyword}美食合集｜吃货必看",
            f"情侣{keyword}旅行vlog，太浪漫了",
            f"{keyword}拍照攻略，出片率超高的机位",
            f"带娃去{keyword}，亲子游攻略分享",
        ]

        authors = [
            "旅行小达人", "美食探店家", "摄影爱好者",
            "草原少女", "自由行攻略", "小红薯旅行记",
            "风景收藏家", "vlog记录者", "探店小能手",
        ]

        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")

        for template in random.sample(templates, min(5, len(templates))):
            days_range = (end_dt - start_dt).days
            random_days = random.randint(0, max(0, days_range))
            publish_time = start_dt + timedelta(days=random_days)

            record = self.create_data_record(
                keyword=keyword,
                title=template,
                content=template + " 超详细的攻略分享，希望对大家有帮助~",
                author=random.choice(authors),
                publish_time=publish_time.strftime("%Y-%m-%d %H:%M:%S"),
                url=f"https://www.xiaohongshu.com/explore/{random.randint(100000000, 999999999)}",
                likes=random.randint(100, 50000),
                comments=random.randint(20, 2000),
                shares=random.randint(10, 1000),
            )
            data.append(record)

        return data
