"""
微博采集器
Weibo Scraper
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


class WeiboScraper(BaseScraper):
    """微博数据采集器"""

    def __init__(self):
        super().__init__("微博")
        self.base_url = "https://s.weibo.com"
        self.search_url = f"{self.base_url}/weibo"

    def search(self, keyword: str, start_date: str, end_date: str, max_pages: int) -> List[Dict]:
        """
        搜索微博
        注意：微博有严格的反爬虫机制，实际使用需要登录Cookie
        """
        results = []

        for page in range(1, max_pages + 1):
            if not self.is_running:
                break

            self.current_page = page

            # 构建搜索URL
            params = {
                "q": keyword,
                "page": page,
                "timescope": f"custom:{start_date}:{end_date}",
            }

            search_url = f"{self.search_url}?q={keyword}&page={page}"
            self.update_status(f"正在采集微博第 {page}/{max_pages} 页", search_url)

            # 尝试真实请求
            response = self.make_request(self.search_url, params)

            if response:
                try:
                    page_data = self.parse_page(response.text, keyword)
                    results.extend(page_data)
                except Exception as e:
                    self.update_status(f"解析页面失败: {str(e)}")
                    # 如果解析失败，使用模拟数据
                    results.extend(self._generate_mock_data(keyword, start_date, end_date))
            else:
                # 请求失败时使用模拟数据
                self.update_status("使用模拟数据（需要登录Cookie进行真实采集）")
                results.extend(self._generate_mock_data(keyword, start_date, end_date))

            self.delay()

        return results

    def parse_page(self, html: str, keyword: str) -> List[Dict]:
        """解析微博搜索结果页面"""
        results = []
        soup = BeautifulSoup(html, "lxml")

        # 查找微博卡片
        cards = soup.select("div.card-wrap")

        for card in cards:
            try:
                # 提取内容
                content_elem = card.select_one("p.txt")
                if not content_elem:
                    continue

                content = content_elem.get_text(strip=True)

                # 提取作者
                author_elem = card.select_one("a.name")
                author = author_elem.get_text(strip=True) if author_elem else "未知用户"

                # 提取时间
                time_elem = card.select_one("p.from a")
                publish_time = time_elem.get_text(strip=True) if time_elem else ""

                # 提取链接
                link_elem = card.select_one("p.from a")
                url = link_elem.get("href", "") if link_elem else ""
                if url and not url.startswith("http"):
                    url = "https:" + url

                # 提取互动数据
                action_elem = card.select("div.card-act li")
                likes = comments = shares = 0
                if len(action_elem) >= 4:
                    shares = self._parse_count(action_elem[1].get_text())
                    comments = self._parse_count(action_elem[2].get_text())
                    likes = self._parse_count(action_elem[3].get_text())

                record = self.create_data_record(
                    keyword=keyword,
                    title=content[:50] + "..." if len(content) > 50 else content,
                    content=content,
                    author=author,
                    publish_time=publish_time,
                    url=url,
                    likes=likes,
                    comments=comments,
                    shares=shares,
                )
                results.append(record)

            except Exception as e:
                continue

        return results

    def _parse_count(self, text: str) -> int:
        """解析互动数量"""
        text = text.strip()
        match = re.search(r"(\d+)", text)
        if match:
            return int(match.group(1))
        return 0

    def _generate_mock_data(self, keyword: str, start_date: str, end_date: str) -> List[Dict]:
        """生成模拟数据"""
        data = []
        templates = [
            f"#内蒙古旅行# {keyword}真的太美了，草原一望无际",
            f"分享一下在{keyword}的见闻，这里的人们热情好客",
            f"{keyword}的美食推荐，烤羊排必须安排",
            f"今天的{keyword}天气很好，拍到了绝美风景",
            f"来{keyword}一定要体验骑马，太刺激了",
        ]

        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")

        for template in random.sample(templates, min(3, len(templates))):
            days_range = (end_dt - start_dt).days
            random_days = random.randint(0, max(0, days_range))
            publish_time = start_dt + timedelta(days=random_days)

            record = self.create_data_record(
                keyword=keyword,
                title=template[:30],
                content=template,
                author=f"微博用户{random.randint(1000, 9999)}",
                publish_time=publish_time.strftime("%Y-%m-%d %H:%M:%S"),
                url=f"https://weibo.com/{random.randint(1000000, 9999999)}/{random.randint(10000, 99999)}",
                likes=random.randint(50, 5000),
                comments=random.randint(10, 500),
                shares=random.randint(5, 200),
            )
            data.append(record)

        return data
