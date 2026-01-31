# 内蒙古形象研究数据采集工具

🏇 一个用于研究内蒙古城市形象的社交媒体数据采集工具，支持微博、小红书、知乎等平台。

## 功能特点

- **可视化Web界面**: 基于Streamlit的友好操作界面
- **多平台支持**: 微博、小红书、知乎
- **灵活的关键词**: 内蒙古、呼和浩特、包头、鄂尔多斯、赤峰、通辽、乌兰察布
- **时间范围筛选**: 支持2022-2025年数据采集
- **实时进度显示**: 显示当前采集状态和正在访问的URL
- **数据预览**: 在线预览采集结果
- **多格式导出**: CSV、Excel、JSON

## 快速开始

### 1. 安装依赖

```bash
cd inner_mongolia_scraper
pip install -r requirements.txt
```

### 2. 启动应用

```bash
streamlit run app.py
```

或使用启动脚本：

```bash
# Linux/Mac
./run.sh

# Windows
run.bat
```

### 3. 访问界面

浏览器打开: http://localhost:8501

## 项目结构

```
inner_mongolia_scraper/
├── app.py                    # Streamlit主应用
├── requirements.txt          # Python依赖
├── README.md                 # 项目说明
├── run.sh                    # Linux启动脚本
├── run.bat                   # Windows启动脚本
├── src/
│   ├── __init__.py
│   ├── config.py             # 配置文件
│   ├── base_scraper.py       # 采集器基类
│   └── scrapers/
│       ├── __init__.py
│       ├── demo_scraper.py   # 演示数据采集器
│       ├── weibo_scraper.py  # 微博采集器
│       ├── xiaohongshu_scraper.py  # 小红书采集器
│       └── zhihu_scraper.py  # 知乎采集器
├── data/                     # 数据存储目录
└── tests/                    # 测试文件
```

## 使用说明

### 数据模式

- **演示模式**: 使用模拟数据演示功能（默认开启）
- **真实模式**: 尝试真实采集（需要处理反爬虫）

### 配置选项

1. **选择平台**: 勾选要采集的平台
2. **选择关键词**: 选择或添加自定义关键词
3. **设置时间范围**: 选择数据的时间范围
4. **调整采集参数**: 设置最大页数和请求间隔

### 数据导出

支持三种格式：
- **CSV**: 兼容Excel，支持中文
- **Excel**: xlsx格式
- **JSON**: 结构化数据

## 数据字段

| 字段 | 说明 |
|------|------|
| platform | 来源平台 |
| keyword | 搜索关键词 |
| title | 标题 |
| content | 内容 |
| author | 作者 |
| publish_time | 发布时间 |
| url | 原文链接 |
| likes | 点赞数 |
| comments | 评论数 |
| shares | 分享数 |
| scraped_at | 采集时间 |

## 注意事项

⚠️ **重要提醒**:

1. 本工具仅用于学术研究目的
2. 请遵守各平台的使用条款和robots.txt
3. 请遵守相关法律法规
4. 建议设置合理的请求间隔，避免对目标网站造成压力
5. 真实采集需要处理平台的反爬虫机制（登录、Cookie等）

## 技术栈

- Python 3.8+
- Streamlit
- Pandas
- BeautifulSoup4
- Requests

## 许可证

本项目仅供学术研究使用。

## 联系方式

如有问题，请提交Issue或联系开发者。
