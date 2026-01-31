"""
内蒙古形象研究数据采集工具 - Web界面
Inner Mongolia Image Research Data Scraper - Streamlit Web Interface
"""

import streamlit as st
import pandas as pd
from datetime import datetime, date
import time
import io
import sys
import os

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from config import KEYWORDS, TIME_RANGE, PLATFORMS, SCRAPING_CONFIG
from scrapers.demo_scraper import DemoScraper
from scrapers.weibo_scraper import WeiboScraper
from scrapers.xiaohongshu_scraper import XiaohongshuScraper
from scrapers.zhihu_scraper import ZhihuScraper


# 页面配置
st.set_page_config(
    page_title="内蒙古形象研究数据采集工具",
    page_icon="🏇",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .status-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        margin: 0.5rem 0;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .url-display {
        font-family: monospace;
        font-size: 0.85rem;
        color: #0066cc;
        word-break: break-all;
    }
</style>
""", unsafe_allow_html=True)


def init_session_state():
    """初始化session状态"""
    if "scraped_data" not in st.session_state:
        st.session_state.scraped_data = []
    if "is_scraping" not in st.session_state:
        st.session_state.is_scraping = False
    if "current_status" not in st.session_state:
        st.session_state.current_status = {}
    if "scraping_log" not in st.session_state:
        st.session_state.scraping_log = []


def get_scraper(platform: str, use_demo: bool = False):
    """获取对应平台的采集器"""
    if use_demo:
        return DemoScraper(f"演示-{platform}")

    scrapers = {
        "weibo": WeiboScraper,
        "xiaohongshu": XiaohongshuScraper,
        "zhihu": ZhihuScraper,
    }
    return scrapers.get(platform, DemoScraper)()


def update_status(platform: str, message: str, url: str = ""):
    """更新采集状态"""
    st.session_state.current_status[platform] = {
        "message": message,
        "url": url,
        "time": datetime.now().strftime("%H:%M:%S")
    }
    st.session_state.scraping_log.append(f"[{datetime.now().strftime('%H:%M:%S')}] [{platform}] {message}")


def export_to_csv(data: list) -> bytes:
    """导出数据为CSV格式"""
    if not data:
        return b""
    df = pd.DataFrame(data)
    return df.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")


def export_to_excel(data: list) -> bytes:
    """导出数据为Excel格式"""
    if not data:
        return b""
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="采集数据")
    return output.getvalue()


def main():
    """主函数"""
    init_session_state()

    # 页面标题
    st.markdown('<h1 class="main-header">🏇 内蒙古形象研究数据采集工具</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">支持微博、小红书、知乎等平台的数据采集</p>', unsafe_allow_html=True)

    # 侧边栏配置
    with st.sidebar:
        st.header("⚙️ 采集配置")

        # 数据模式选择
        st.subheader("📊 数据模式")
        use_demo = st.checkbox(
            "使用演示数据",
            value=True,
            help="勾选后使用模拟数据进行演示，取消后尝试真实采集（需要处理反爬虫）"
        )

        # 平台选择
        st.subheader("📱 选择平台")
        selected_platforms = []
        col1, col2 = st.columns(2)
        with col1:
            if st.checkbox("微博", value=True):
                selected_platforms.append("weibo")
            if st.checkbox("小红书", value=True):
                selected_platforms.append("xiaohongshu")
        with col2:
            if st.checkbox("知乎", value=True):
                selected_platforms.append("zhihu")

        # 关键词选择
        st.subheader("🔍 选择关键词")
        selected_keywords = st.multiselect(
            "选择要采集的关键词",
            options=KEYWORDS,
            default=KEYWORDS[:3],
            help="可多选，建议不超过5个以控制采集时间"
        )

        # 自定义关键词
        custom_keyword = st.text_input("添加自定义关键词", placeholder="输入自定义关键词")
        if custom_keyword and custom_keyword not in selected_keywords:
            selected_keywords.append(custom_keyword)

        # 时间范围
        st.subheader("📅 时间范围")
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input(
                "开始日期",
                value=date(TIME_RANGE["start_year"], 1, 1),
                min_value=date(2020, 1, 1),
                max_value=date.today()
            )
        with col2:
            end_date = st.date_input(
                "结束日期",
                value=date(TIME_RANGE["end_year"], 12, 31),
                min_value=date(2020, 1, 1),
                max_value=date.today()
            )

        # 采集设置
        st.subheader("🔧 采集设置")
        max_pages = st.slider(
            "每个关键词最大页数",
            min_value=1,
            max_value=20,
            value=5,
            help="页数越多，采集数据越多，但耗时越长"
        )

        request_delay = st.slider(
            "请求间隔(秒)",
            min_value=0.5,
            max_value=5.0,
            value=2.0,
            step=0.5,
            help="间隔越长，被封禁风险越小"
        )

    # 主内容区
    main_col1, main_col2 = st.columns([2, 1])

    with main_col1:
        # 操作按钮
        col1, col2, col3 = st.columns([1, 1, 1])

        with col1:
            start_button = st.button(
                "🚀 开始采集",
                type="primary",
                disabled=st.session_state.is_scraping or not selected_platforms or not selected_keywords,
                use_container_width=True
            )

        with col2:
            stop_button = st.button(
                "⏹️ 停止采集",
                disabled=not st.session_state.is_scraping,
                use_container_width=True
            )

        with col3:
            clear_button = st.button(
                "🗑️ 清空数据",
                disabled=st.session_state.is_scraping,
                use_container_width=True
            )

        # 处理按钮点击
        if clear_button:
            st.session_state.scraped_data = []
            st.session_state.scraping_log = []
            st.session_state.current_status = {}
            st.rerun()

        if stop_button:
            st.session_state.is_scraping = False
            st.warning("正在停止采集...")

        # 开始采集
        if start_button:
            st.session_state.is_scraping = True
            st.session_state.scraped_data = []
            st.session_state.scraping_log = []

            # 创建进度容器
            progress_container = st.container()
            status_container = st.container()

            with progress_container:
                st.subheader("📊 采集进度")
                overall_progress = st.progress(0)
                progress_text = st.empty()

            with status_container:
                st.subheader("📡 实时状态")
                status_placeholder = st.empty()
                url_placeholder = st.empty()

            # 计算总任务数
            total_tasks = len(selected_platforms) * len(selected_keywords)
            completed_tasks = 0

            all_data = []

            for platform in selected_platforms:
                if not st.session_state.is_scraping:
                    break

                # 获取采集器
                scraper = get_scraper(platform, use_demo)
                scraper.request_delay = request_delay

                # 设置状态回调
                def status_callback(p, msg, url):
                    status_placeholder.markdown(f"""
                    <div class="status-box">
                        <strong>平台:</strong> {PLATFORMS.get(p, {}).get('name', p)}<br>
                        <strong>状态:</strong> {msg}
                    </div>
                    """, unsafe_allow_html=True)
                    if url:
                        url_placeholder.markdown(f"""
                        <div class="status-box">
                            <strong>当前URL:</strong><br>
                            <span class="url-display">{url}</span>
                        </div>
                        """, unsafe_allow_html=True)

                scraper.set_status_callback(status_callback)

                for keyword in selected_keywords:
                    if not st.session_state.is_scraping:
                        break

                    status_placeholder.info(f"正在采集 [{PLATFORMS.get(platform, {}).get('name', platform)}] 关键词: {keyword}")

                    try:
                        # 执行采集
                        data = scraper.search(
                            keyword=keyword,
                            start_date=start_date.strftime("%Y-%m-%d"),
                            end_date=end_date.strftime("%Y-%m-%d"),
                            max_pages=max_pages
                        )
                        all_data.extend(data)

                    except Exception as e:
                        st.error(f"采集出错: {str(e)}")

                    completed_tasks += 1
                    progress = completed_tasks / total_tasks
                    overall_progress.progress(progress)
                    progress_text.text(f"进度: {completed_tasks}/{total_tasks} ({progress*100:.1f}%)")

            # 保存数据
            st.session_state.scraped_data = all_data
            st.session_state.is_scraping = False

            if all_data:
                st.success(f"✅ 采集完成！共采集 {len(all_data)} 条数据")
            else:
                st.warning("⚠️ 未采集到数据")

            st.rerun()

    with main_col2:
        # 统计信息
        st.subheader("📈 数据统计")

        if st.session_state.scraped_data:
            df = pd.DataFrame(st.session_state.scraped_data)

            # 总条数
            st.metric("总数据量", f"{len(df)} 条")

            # 按平台统计
            if "platform" in df.columns:
                platform_counts = df["platform"].value_counts()
                st.write("**按平台分布:**")
                for platform, count in platform_counts.items():
                    st.write(f"- {platform}: {count} 条")

            # 按关键词统计
            if "keyword" in df.columns:
                keyword_counts = df["keyword"].value_counts()
                st.write("**按关键词分布:**")
                for keyword, count in keyword_counts.head(5).items():
                    st.write(f"- {keyword}: {count} 条")
        else:
            st.info("暂无数据")

    # 数据预览和导出
    st.markdown("---")

    if st.session_state.scraped_data:
        st.subheader("📋 数据预览")

        df = pd.DataFrame(st.session_state.scraped_data)

        # 筛选器
        col1, col2, col3 = st.columns(3)
        with col1:
            filter_platform = st.selectbox(
                "按平台筛选",
                options=["全部"] + list(df["platform"].unique())
            )
        with col2:
            filter_keyword = st.selectbox(
                "按关键词筛选",
                options=["全部"] + list(df["keyword"].unique())
            )
        with col3:
            sort_by = st.selectbox(
                "排序方式",
                options=["采集时间", "点赞数", "评论数", "分享数"]
            )

        # 应用筛选
        filtered_df = df.copy()
        if filter_platform != "全部":
            filtered_df = filtered_df[filtered_df["platform"] == filter_platform]
        if filter_keyword != "全部":
            filtered_df = filtered_df[filtered_df["keyword"] == filter_keyword]

        # 应用排序
        sort_map = {
            "采集时间": "scraped_at",
            "点赞数": "likes",
            "评论数": "comments",
            "分享数": "shares"
        }
        filtered_df = filtered_df.sort_values(
            by=sort_map[sort_by],
            ascending=False
        )

        # 显示数据
        st.dataframe(
            filtered_df,
            use_container_width=True,
            height=400
        )

        # 导出按钮
        st.subheader("💾 数据导出")
        col1, col2, col3 = st.columns(3)

        with col1:
            csv_data = export_to_csv(st.session_state.scraped_data)
            st.download_button(
                label="📥 下载 CSV",
                data=csv_data,
                file_name=f"inner_mongolia_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:
            try:
                excel_data = export_to_excel(st.session_state.scraped_data)
                st.download_button(
                    label="📥 下载 Excel",
                    data=excel_data,
                    file_name=f"inner_mongolia_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
            except Exception:
                st.button("📥 下载 Excel (需要openpyxl)", disabled=True, use_container_width=True)

        with col3:
            json_data = df.to_json(orient="records", force_ascii=False, indent=2)
            st.download_button(
                label="📥 下载 JSON",
                data=json_data,
                file_name=f"inner_mongolia_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json",
                use_container_width=True
            )

    # 采集日志
    if st.session_state.scraping_log:
        with st.expander("📜 采集日志", expanded=False):
            for log in st.session_state.scraping_log[-50:]:  # 只显示最近50条
                st.text(log)

    # 页脚
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9rem;">
        <p>内蒙古形象研究数据采集工具 v1.0.0</p>
        <p>⚠️ 注意：请遵守各平台的使用条款和相关法律法规，仅用于学术研究目的</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
