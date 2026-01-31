"""
演示数据采集器
Demo Scraper - 生成模拟数据用于测试和演示
"""

import random
import time
from datetime import datetime, timedelta
from typing import List, Dict
import sys
import os

# 添加父目录到路径以支持导入
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from ..base_scraper import BaseScraper
except ImportError:
    from base_scraper import BaseScraper


class DemoScraper(BaseScraper):
    """演示数据采集器 - 生成模拟数据用于测试界面功能"""

    # 模拟内容模板
    CONTENT_TEMPLATES = {
        "内蒙古": [
            "内蒙古的草原真的太美了！一望无际的绿色，让人心旷神怡",
            "今天去了内蒙古，体验了正宗的蒙古族美食，烤全羊太香了",
            "内蒙古自驾游攻略分享，这条路线一定要收藏",
            "内蒙古的星空太震撼了，银河肉眼可见",
            "分享一下我在内蒙古的骑马体验，太刺激了",
        ],
        "呼和浩特": [
            "呼和浩特美食探店，这家奶茶店太绝了",
            "呼和浩特大召寺，感受藏传佛教文化",
            "周末去呼和浩特逛了逛，城市发展真快",
            "呼和浩特的夜景很美，推荐大家来看看",
            "在呼和浩特吃到了最正宗的烧麦",
        ],
        "包头": [
            "包头钢铁城的工业风景，别有一番风味",
            "包头南海湿地公园，城市里的绿洲",
            "分享包头的稀土科技馆，很有教育意义",
            "包头的羊肉真的太好吃了，肉质鲜嫩",
            "包头希拉穆仁草原一日游，超值体验",
        ],
        "鄂尔多斯": [
            "鄂尔多斯响沙湾，沙漠中的奇观",
            "鄂尔多斯的康巴什新城，很有未来感",
            "成吉思汗陵，感受蒙古族历史文化",
            "鄂尔多斯野生动物园，孩子们玩得很开心",
            "鄂尔多斯的经济发展真的很快",
        ],
        "赤峰": [
            "赤峰克什克腾旗，地质奇观太壮观了",
            "赤峰的玉龙沙湖，沙漠与湖泊的完美结合",
            "分享赤峰阿斯哈图石林的照片，大自然的鬼斧神工",
            "赤峰的对夹太好吃了，外酥里嫩",
            "赤峰红山文化遗址，了解中华文明起源",
        ],
        "通辽": [
            "通辽科尔沁草原，马背上的民族文化",
            "通辽的蒙古族婚礼，体验传统习俗",
            "分享通辽大青沟自然保护区的美景",
            "通辽的牛肉干真的很正宗",
            "通辽珠日河草原旅游区，放松身心的好去处",
        ],
        "乌兰察布": [
            "乌兰察布辉腾锡勒草原，风车与草原的浪漫",
            "乌兰察布火山地质公园，感受大自然的力量",
            "乌兰察布岱海，内蒙古的大海",
            "乌兰察布的土豆真的很好吃",
            "乌兰察布察哈尔右翼后旗，草原深处的美景",
        ],
    }

    PLATFORMS_SIM = ["微博", "小红书", "知乎"]
    AUTHORS = [
        "草原行者", "蒙古风情", "旅行达人小王", "美食探索家",
        "北方的雪", "自驾游爱好者", "摄影师阿杰", "生活记录者",
        "文化传承人", "旅游博主lily", "风景猎人", "美好生活家",
    ]

    def __init__(self, platform_name: str = "演示数据"):
        super().__init__(platform_name)
        self.simulated_delay = 0.5  # 模拟延迟时间

    def search(self, keyword: str, start_date: str, end_date: str, max_pages: int) -> List[Dict]:
        """模拟搜索过程"""
        results = []
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")

        for page in range(1, max_pages + 1):
            if not self.is_running:
                break

            self.current_page = page
            fake_url = f"https://demo.example.com/search?q={keyword}&page={page}"
            self.update_status(f"正在采集第 {page}/{max_pages} 页", fake_url)

            # 模拟网络延迟
            time.sleep(self.simulated_delay)

            # 生成模拟数据
            page_data = self._generate_page_data(keyword, start_dt, end_dt)
            results.extend(page_data)

        return results

    def _generate_page_data(self, keyword: str, start_dt: datetime, end_dt: datetime) -> List[Dict]:
        """生成一页的模拟数据"""
        data = []
        # 每页生成3-8条数据
        num_items = random.randint(3, 8)

        # 获取该关键词的内容模板
        templates = self.CONTENT_TEMPLATES.get(keyword, self.CONTENT_TEMPLATES["内蒙古"])

        for _ in range(num_items):
            # 随机选择平台（用于演示）
            platform = random.choice(self.PLATFORMS_SIM)

            # 随机生成发布时间
            days_range = (end_dt - start_dt).days
            random_days = random.randint(0, max(0, days_range))
            publish_time = start_dt + timedelta(days=random_days)

            # 生成内容
            content = random.choice(templates)
            title = content[:20] + "..." if len(content) > 20 else content

            record = self.create_data_record(
                keyword=keyword,
                title=title,
                content=content,
                author=random.choice(self.AUTHORS),
                publish_time=publish_time.strftime("%Y-%m-%d %H:%M:%S"),
                url=f"https://demo.example.com/post/{random.randint(10000, 99999)}",
                likes=random.randint(10, 10000),
                comments=random.randint(0, 500),
                shares=random.randint(0, 200),
            )
            # 覆盖平台名称为模拟的平台
            record["platform"] = platform
            data.append(record)

        return data

    def parse_page(self, html: str, keyword: str) -> List[Dict]:
        """解析页面（演示模式不需要实际解析）"""
        return []
