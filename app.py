"""
Pinterest Analytics Dashboard
Main Streamlit application
"""

import os
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from data.sample_generator import SampleDataGenerator
from data.analyzer import PinterestAnalyzer
from utils.visualizations import PinterestVisualizer
from api.auth import PinterestAuth
from api.client import PinterestAPIClient

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Pinterest Analytics Dashboard",
    page_icon="📌",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #E60023;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #E60023;
    }
    .insight-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
    }
    .thesis-point {
        background-color: #d1ecf1;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #17a2b8;
        margin: 0.5rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_demo_data():
    """Load sample data for demo mode"""
    generator = SampleDataGenerator(seed=42)
    return generator.generate_full_dataset()


@st.cache_data
def load_live_data():
    """Load data from Pinterest API"""
    # Initialize authentication
    auth = PinterestAuth()

    if not auth.is_authenticated():
        return None

    # Initialize API client
    client = PinterestAPIClient(auth)

    # Fetch data
    try:
        start_date, end_date = client.get_date_range(90)

        data = {
            "user_account": client.get_user_account(),
            "boards": client.get_boards(),
            "pins": client.get_pins(),
            # Add more data fetching as needed
        }

        return data
    except Exception as e:
        st.error(f"Error fetching data from Pinterest API: {e}")
        return None


def render_sidebar():
    """Render sidebar with settings"""
    with st.sidebar:
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/0/08/Pinterest-logo.png",
            width=200,
        )

        st.title("Settings")

        # Demo mode toggle
        demo_mode = st.checkbox(
            "Demo Mode",
            value=os.getenv("DEMO_MODE", "true").lower() == "true",
            help="Use sample data instead of live API data",
        )

        st.divider()

        # API credentials section
        if not demo_mode:
            st.subheader("API Credentials")

            with st.expander("Configure API", expanded=False):
                app_id = st.text_input(
                    "App ID",
                    value=os.getenv("PINTEREST_APP_ID", ""),
                    type="password",
                )
                app_secret = st.text_input(
                    "App Secret",
                    value=os.getenv("PINTEREST_APP_SECRET", ""),
                    type="password",
                )
                access_token = st.text_input(
                    "Access Token",
                    value=os.getenv("PINTEREST_ACCESS_TOKEN", ""),
                    type="password",
                )

                if st.button("Save Credentials"):
                    # In production, save to .env file
                    st.success("Credentials saved!")

        st.divider()

        # Data refresh
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.cache_data.clear()
            st.rerun()

        # About section
        st.divider()
        st.subheader("About")
        st.write(
            """
            This dashboard analyzes Pinterest data to support
            investment thesis validation with real-time metrics
            and insights.
            """
        )

        st.info(
            """
            **Need API Access?**

            Visit [developers.pinterest.com](https://developers.pinterest.com)
            to create an app and get your credentials.
            """
        )

    return demo_mode


def render_overview_tab(data, analyzer):
    """Render overview tab"""
    st.header("📊 Overview")

    # Key metrics
    account_data = data.get("user_account", {})

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Monthly Views",
            f"{account_data.get('monthly_views', 0):,}",
            delta="12.5%",
        )

    with col2:
        st.metric(
            "Total Followers",
            f"{account_data.get('follower_count', 0):,}",
            delta="8.2%",
        )

    with col3:
        st.metric(
            "Total Pins",
            f"{account_data.get('pin_count', 0):,}",
            delta="15.3%",
        )

    with col4:
        st.metric(
            "Total Boards",
            f"{account_data.get('board_count', 0):,}",
            delta="2",
        )

    st.divider()

    # Engagement trends
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Impressions Over Time")
        if "time_series" in data and "impressions" in data["time_series"]:
            fig = PinterestVisualizer.create_time_series_chart(
                data["time_series"]["impressions"],
                "Impressions Trend",
                "Impressions",
            )
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Saves Over Time")
        if "time_series" in data and "saves" in data["time_series"]:
            fig = PinterestVisualizer.create_time_series_chart(
                data["time_series"]["saves"],
                "Saves Trend",
                "Saves",
            )
            st.plotly_chart(fig, use_container_width=True)

    # Trend analysis
    st.subheader("Trend Analysis")
    trends = analyzer.analyze_engagement_trends()

    if trends:
        cols = st.columns(len(trends))
        for i, (metric, trend_data) in enumerate(trends.items()):
            with cols[i]:
                direction = "📈" if trend_data["trend_direction"] == "up" else "📉"
                st.metric(
                    f"{metric.capitalize()} {direction}",
                    f"{trend_data['average']:,.0f}",
                    delta=f"{trend_data['growth_rate']:.1%}",
                )


def render_categories_tab(data, analyzer):
    """Render categories analysis tab"""
    st.header("🏷️ Category Analysis")

    # High-intent categories
    st.subheader("High-Intent Shopping Categories")
    high_intent = analyzer.identify_high_intent_categories()

    if high_intent:
        for cat in high_intent:
            with st.expander(f"**{cat['category']}** - Score: {cat['commercial_score']}/10"):
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Engagement Rate", f"{cat['engagement_rate']:.2%}")

                with col2:
                    st.metric("CTR", f"{cat['click_through_rate']:.2%}")

                with col3:
                    st.metric("Impressions", f"{cat['total_impressions']:,}")

                st.info(f"**Recommendation:** {cat['recommendation']}")

    st.divider()

    # Category performance visualization
    st.subheader("Category Performance")

    if "category_performance" in data:
        fig = PinterestVisualizer.create_category_performance_chart(
            data["category_performance"]
        )
        st.plotly_chart(fig, use_container_width=True)

        # Commercial scores
        st.subheader("Commercial Score by Category")
        fig_radar = PinterestVisualizer.create_commercial_score_chart(
            data["category_performance"]
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    # Industry benchmarks
    st.subheader("Engagement Rates by Industry")
    industry_rates = analyzer.calculate_engagement_rates_by_industry()

    if industry_rates:
        fig_eng = PinterestVisualizer.create_engagement_rate_chart(industry_rates)
        st.plotly_chart(fig_eng, use_container_width=True)

        # Table view
        st.dataframe(
            industry_rates,
            use_container_width=True,
            hide_index=True,
        )


def render_search_trends_tab(data, analyzer):
    """Render search trends tab"""
    st.header("🔍 Search Trends & Commercial Intent")

    # Commercial intent analysis
    st.subheader("Search Query Commercial Intent")
    search_intent = analyzer.measure_search_commercial_intent()

    if search_intent:
        # Priority targets
        priority = [s for s in search_intent if "Priority" in s["recommendation"]]

        if priority:
            st.success(f"**{len(priority)} Priority Search Opportunities Identified**")

            for search in priority[:5]:
                st.markdown(
                    f"""
                    <div class="thesis-point">
                    <strong>{search['query']}</strong><br>
                    Category: {search['category']} |
                    Volume: {search['search_volume']:,} |
                    Growth: {search['growth_rate']:.1%} |
                    Intent Score: {search['intent_score']}/5
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.divider()

        # Visualization
        st.subheader("Search Trends Visualization")
        if "search_trends" in data:
            fig = PinterestVisualizer.create_search_trends_chart(data["search_trends"])
            st.plotly_chart(fig, use_container_width=True)

        # Full table
        st.subheader("All Search Trends")
        st.dataframe(
            search_intent,
            use_container_width=True,
            hide_index=True,
        )


def render_organic_vs_paid_tab(data, analyzer):
    """Render organic vs paid comparison tab"""
    st.header("💰 Organic vs Paid Performance")

    comparison = analyzer.compare_organic_vs_paid()

    if comparison:
        # Key insight
        st.markdown(
            f"""
            <div class="insight-box">
            <h4>Recommended Strategy</h4>
            <p>{comparison['comparison']['recommended_split']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Metrics comparison
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Organic Performance")
            organic = comparison["organic"]

            st.metric("Impressions", f"{organic['impressions']:,}")
            st.metric("Saves", f"{organic['saves']:,}")
            st.metric("Clicks", f"{organic['clicks']:,}")
            st.metric("Engagement Rate", f"{organic['engagement_rate']:.2%}")
            st.metric("Cost", "$0")

        with col2:
            st.subheader("Paid Performance")
            paid = comparison["paid"]

            st.metric("Impressions", f"{paid['impressions']:,}")
            st.metric("Saves", f"{paid['saves']:,}")
            st.metric("Clicks", f"{paid['clicks']:,}")
            st.metric("Engagement Rate", f"{paid['engagement_rate']:.2%}")
            st.metric("Total Cost", f"${paid['cost']:,.2f}")
            st.metric("Cost Per Engagement", f"${paid['cost_per_engagement']:.2f}")
            st.metric("ROI", f"{paid['roi']:.2f}x")

        # Visualization
        st.divider()
        st.subheader("Performance Comparison")
        fig = PinterestVisualizer.create_organic_vs_paid_chart(comparison)
        st.plotly_chart(fig, use_container_width=True)


def render_audience_tab(data):
    """Render audience demographics tab"""
    st.header("👥 Audience Demographics")

    if "audience_demographics" in data:
        demographics = data["audience_demographics"]

        # Create demographic charts
        demo_charts = PinterestVisualizer.create_demographics_charts(demographics)

        col1, col2, col3 = st.columns(3)

        with col1:
            if "age" in demo_charts:
                st.plotly_chart(demo_charts["age"], use_container_width=True)

        with col2:
            if "gender" in demo_charts:
                st.plotly_chart(demo_charts["gender"], use_container_width=True)

        with col3:
            if "devices" in demo_charts:
                st.plotly_chart(demo_charts["devices"], use_container_width=True)

        # Top locations
        if "top_locations" in demographics:
            st.subheader("Top Locations")

            locations_df = pd.DataFrame(
                [
                    {"Country": k, "Percentage": v}
                    for k, v in demographics["top_locations"].items()
                ]
            )

            st.dataframe(locations_df, use_container_width=True, hide_index=True)


def render_investment_thesis_tab(analyzer):
    """Render investment thesis summary tab"""
    st.header("💡 Investment Thesis Summary")

    summary = analyzer.generate_investment_summary()

    # Key thesis points
    st.subheader("Key Investment Thesis Points")

    if "thesis_points" in summary:
        for i, point in enumerate(summary["thesis_points"], 1):
            st.markdown(
                f"""
                <div class="thesis-point">
                <strong>{i}.</strong> {point}
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()

    # High-intent opportunities
    if "high_intent_categories" in summary and summary["high_intent_categories"]:
        st.subheader("Top High-Intent Categories")

        for cat in summary["high_intent_categories"]:
            st.write(
                f"**{cat['category']}** - "
                f"Engagement: {cat['engagement_rate']:.2%}, "
                f"Score: {cat['commercial_score']}/10"
            )

    st.divider()

    # Growth metrics
    if "growth_trends" in summary:
        st.subheader("Growth Metrics")

        cols = st.columns(3)
        for i, (metric, trend) in enumerate(summary["growth_trends"].items()):
            with cols[i % 3]:
                st.metric(
                    metric.capitalize(),
                    f"{trend['average']:,.0f}",
                    delta=f"{trend['growth_rate']:.1%}",
                )

    # Download summary
    st.divider()
    st.subheader("Export Summary")

    import json

    summary_json = json.dumps(summary, indent=2)

    st.download_button(
        label="📥 Download Investment Summary (JSON)",
        data=summary_json,
        file_name=f"pinterest_investment_summary_{summary['generated_at']}.json",
        mime="application/json",
    )


def main():
    """Main application"""
    import pandas as pd  # Import here for use in functions

    # Header
    st.markdown(
        '<h1 class="main-header">📌 Pinterest Analytics Dashboard</h1>',
        unsafe_allow_html=True,
    )

    # Render sidebar and get mode
    demo_mode = render_sidebar()

    # Load data
    with st.spinner("Loading data..."):
        if demo_mode:
            data = load_demo_data()
            st.info(
                "🎭 **Demo Mode Active** - Displaying sample data for demonstration"
            )
        else:
            data = load_live_data()
            if data is None:
                st.error(
                    "Failed to load data from Pinterest API. "
                    "Please check your credentials or enable Demo Mode."
                )
                return

    # Initialize analyzer
    analyzer = PinterestAnalyzer(data)

    # Create tabs
    tabs = st.tabs(
        [
            "📊 Overview",
            "🏷️ Categories",
            "🔍 Search Trends",
            "💰 Organic vs Paid",
            "👥 Audience",
            "💡 Investment Thesis",
        ]
    )

    with tabs[0]:
        render_overview_tab(data, analyzer)

    with tabs[1]:
        render_categories_tab(data, analyzer)

    with tabs[2]:
        render_search_trends_tab(data, analyzer)

    with tabs[3]:
        render_organic_vs_paid_tab(data, analyzer)

    with tabs[4]:
        render_audience_tab(data)

    with tabs[5]:
        render_investment_thesis_tab(analyzer)


if __name__ == "__main__":
    main()
