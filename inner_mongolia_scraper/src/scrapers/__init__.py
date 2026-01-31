"""
平台采集器模块
Platform Scrapers Module
"""

from .weibo_scraper import WeiboScraper
from .xiaohongshu_scraper import XiaohongshuScraper
from .zhihu_scraper import ZhihuScraper
from .demo_scraper import DemoScraper

__all__ = ["WeiboScraper", "XiaohongshuScraper", "ZhihuScraper", "DemoScraper"]
