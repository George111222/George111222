"""
配置文件 - 内蒙古形象研究数据采集工具
Configuration for Inner Mongolia Image Research Data Scraper
"""

# 搜索关键词 / Search Keywords
KEYWORDS = [
    "内蒙古",
    "呼和浩特",
    "包头",
    "鄂尔多斯",
    "赤峰",
    "通辽",
    "乌兰察布",
]

# 时间范围 / Time Range
TIME_RANGE = {
    "start_year": 2022,
    "end_year": 2025,
}

# 支持的平台 / Supported Platforms
PLATFORMS = {
    "weibo": {
        "name": "微博",
        "base_url": "https://s.weibo.com",
        "enabled": True,
    },
    "xiaohongshu": {
        "name": "小红书",
        "base_url": "https://www.xiaohongshu.com",
        "enabled": True,
    },
    "zhihu": {
        "name": "知乎",
        "base_url": "https://www.zhihu.com",
        "enabled": True,
    },
}

# 采集设置 / Scraping Settings
SCRAPING_CONFIG = {
    "request_delay": 2.0,  # 请求间隔(秒)
    "max_retries": 3,  # 最大重试次数
    "timeout": 30,  # 请求超时(秒)
    "max_pages_per_keyword": 10,  # 每个关键词最大采集页数
    "items_per_page": 20,  # 每页条目数
}

# 数据字段 / Data Fields
DATA_FIELDS = [
    "platform",  # 平台
    "keyword",  # 关键词
    "title",  # 标题
    "content",  # 内容
    "author",  # 作者
    "publish_time",  # 发布时间
    "url",  # 链接
    "likes",  # 点赞数
    "comments",  # 评论数
    "shares",  # 分享数
    "scraped_at",  # 采集时间
]

# 导出设置 / Export Settings
EXPORT_CONFIG = {
    "default_format": "csv",
    "encoding": "utf-8-sig",  # 支持中文的CSV编码
    "supported_formats": ["csv", "xlsx", "json"],
}
