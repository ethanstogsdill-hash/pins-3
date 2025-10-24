"""
Data Export Page
Export analytics data to CSV/Excel
"""

import sys
from pathlib import Path
from datetime import datetime

import streamlit as st

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from data.sample_generator import SampleDataGenerator
from data.analyzer import PinterestAnalyzer
from utils.export import DataExporter, prepare_export_data

st.set_page_config(
    page_title="Export Data - Pinterest Analytics",
    page_icon="📥",
    layout="wide",
)

st.title("📥 Export Data")

# Load demo data
@st.cache_data
def load_data():
    generator = SampleDataGenerator(seed=42)
    return generator.generate_full_dataset()


data = load_data()
analyzer = PinterestAnalyzer(data)

st.info(
    """
    Export your Pinterest analytics data to CSV or Excel format for further analysis,
    presentations, or integration with other tools.
    """
)

# Quick exports section
st.header("Quick Exports")

col1, col2, col3 = st.columns(3)

with col1:
    # Export category performance
    st.subheader("Category Performance")

    category_perf = analyzer.identify_high_intent_categories()

    if category_perf:
        exporter = DataExporter()
        csv_data = exporter.export_to_csv_bytes(category_perf)

        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name=f"category_performance_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True,
        )

        st.caption(f"{len(category_perf)} high-intent categories")

with col2:
    # Export search trends
    st.subheader("Search Trends")

    search_trends = analyzer.measure_search_commercial_intent()

    if search_trends:
        exporter = DataExporter()
        csv_data = exporter.export_to_csv_bytes(search_trends)

        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name=f"search_trends_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True,
        )

        st.caption(f"{len(search_trends)} search queries analyzed")

with col3:
    # Export engagement rates
    st.subheader("Industry Engagement")

    industry_engagement = analyzer.calculate_engagement_rates_by_industry()

    if industry_engagement:
        exporter = DataExporter()
        csv_data = exporter.export_to_csv_bytes(industry_engagement)

        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name=f"industry_engagement_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True,
        )

        st.caption(f"{len(industry_engagement)} industries analyzed")

st.divider()

# Comprehensive export
st.header("Comprehensive Export")

st.write(
    """
    Generate a complete Excel workbook with all analytics data organized into
    separate sheets for easy analysis.
    """
)

col1, col2 = st.columns([2, 1])

with col1:
    # Preview what will be exported
    st.subheader("Export Contents")

    export_sheets = prepare_export_data(data, analyzer)

    for sheet_name, sheet_data in export_sheets.items():
        with st.expander(f"📄 {sheet_name} ({len(sheet_data)} rows)"):
            st.dataframe(sheet_data.head(5), use_container_width=True)

with col2:
    st.subheader("Export Options")

    include_charts = st.checkbox("Include visualizations", value=False, disabled=True)
    st.caption("Coming soon in premium version")

    include_raw = st.checkbox("Include raw pin data", value=True)

    # Export button
    if st.button("📥 Generate Excel Report", type="primary", use_container_width=True):
        with st.spinner("Generating comprehensive report..."):
            exporter = DataExporter()

            # Prepare sheets
            sheets_to_export = export_sheets.copy()

            if not include_raw and "Pins" in sheets_to_export:
                del sheets_to_export["Pins"]

            # Generate Excel
            excel_data = exporter.export_to_excel_bytes(sheets_to_export)

            st.success("✓ Report generated successfully!")

            st.download_button(
                label="📥 Download Excel Report",
                data=excel_data,
                file_name=f"pinterest_analytics_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )

st.divider()

# Investment thesis report
st.header("Investment Thesis Report")

st.write(
    """
    Generate a professional investment report with key insights, metrics, and
    recommendations for your pitch.
    """
)

col1, col2 = st.columns([2, 1])

with col1:
    summary = analyzer.generate_investment_summary()

    st.subheader("Report Contents")

    # Key metrics preview
    with st.expander("📊 Key Metrics"):
        if "key_metrics" in summary:
            for metric, value in summary["key_metrics"].items():
                st.metric(metric.replace("_", " ").title(), f"{value:,}")

    # Thesis points preview
    with st.expander("💡 Investment Thesis Points"):
        if "thesis_points" in summary:
            for i, point in enumerate(summary["thesis_points"], 1):
                st.write(f"{i}. {point}")

    # Opportunities preview
    with st.expander("🎯 Top Opportunities"):
        if "opportunities" in summary:
            for opp in summary["opportunities"][:3]:
                st.write(f"- **{opp['query']}**: {opp['recommendation']}")

with col2:
    st.subheader("Generate Report")

    report_format = st.radio(
        "Format",
        ["Excel (Recommended)", "JSON"],
    )

    if st.button(
        "📥 Generate Investment Report",
        type="primary",
        use_container_width=True,
    ):
        with st.spinner("Generating investment report..."):
            if report_format == "Excel (Recommended)":
                exporter = DataExporter()

                # Prepare comprehensive investment report
                category_performance = analyzer.identify_high_intent_categories()
                search_trends = analyzer.measure_search_commercial_intent()
                organic_vs_paid = analyzer.compare_organic_vs_paid()

                # Create sheets
                sheets = {}

                # Executive Summary
                exec_summary = {
                    "Generated": summary.get("generated_at", ""),
                    "Monthly Views": summary.get("key_metrics", {}).get(
                        "monthly_views", 0
                    ),
                    "Total Followers": summary.get("key_metrics", {}).get(
                        "follower_count", 0
                    ),
                }
                sheets["Executive Summary"] = [exec_summary]

                # Thesis points
                if summary.get("thesis_points"):
                    sheets["Investment Thesis"] = [
                        {"Point": i + 1, "Description": point}
                        for i, point in enumerate(summary["thesis_points"])
                    ]

                # Add other data
                if category_performance:
                    sheets["High-Intent Categories"] = category_performance

                if search_trends:
                    sheets["Search Opportunities"] = search_trends[:30]

                if organic_vs_paid:
                    sheets["Organic vs Paid"] = [
                        {"Type": "Organic", **organic_vs_paid["organic"]},
                        {"Type": "Paid", **organic_vs_paid["paid"]},
                    ]

                excel_data = exporter.export_to_excel_bytes(sheets)

                st.success("✓ Investment report generated!")

                st.download_button(
                    label="📥 Download Investment Report",
                    data=excel_data,
                    file_name=f"pinterest_investment_report_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True,
                )

            else:  # JSON
                import json

                json_data = json.dumps(summary, indent=2)

                st.success("✓ Investment report generated!")

                st.download_button(
                    label="📥 Download Investment Report (JSON)",
                    data=json_data,
                    file_name=f"pinterest_investment_report_{datetime.now().strftime('%Y%m%d')}.json",
                    mime="application/json",
                    use_container_width=True,
                )

st.divider()

# Custom export
st.header("Custom Export")

st.write("Select specific data to export:")

col1, col2 = st.columns(2)

with col1:
    export_boards = st.checkbox("Boards Data", value=True)
    export_pins = st.checkbox("Pins Data", value=False)
    export_categories = st.checkbox("Category Performance", value=True)
    export_search = st.checkbox("Search Trends", value=True)

with col2:
    export_timeseries = st.checkbox("Time Series Data", value=False)
    export_organic_paid = st.checkbox("Organic vs Paid", value=True)
    export_demographics = st.checkbox("Audience Demographics", value=True)

if st.button("📥 Export Selected Data", use_container_width=True):
    with st.spinner("Preparing export..."):
        exporter = DataExporter()
        custom_sheets = {}

        if export_boards and "boards" in data:
            custom_sheets["Boards"] = data["boards"]

        if export_pins and "pins" in data:
            custom_sheets["Pins"] = data["pins"]

        if export_categories:
            custom_sheets["Category Performance"] = analyzer.identify_high_intent_categories()

        if export_search:
            custom_sheets["Search Trends"] = analyzer.measure_search_commercial_intent()

        if export_timeseries and "time_series" in data:
            for metric, ts_data in data["time_series"].items():
                custom_sheets[f"TimeSeries_{metric}"] = ts_data

        if export_organic_paid:
            ovp = analyzer.compare_organic_vs_paid()
            if ovp:
                custom_sheets["Organic vs Paid"] = [
                    {"Type": "Organic", **ovp["organic"]},
                    {"Type": "Paid", **ovp["paid"]},
                ]

        if export_demographics and "audience_demographics" in data:
            demo = data["audience_demographics"]
            # Flatten demographics for export
            demo_list = []
            for category, values in demo.items():
                for key, value in values.items():
                    demo_list.append({
                        "Category": category,
                        "Segment": key,
                        "Value": value,
                    })
            custom_sheets["Demographics"] = demo_list

        if custom_sheets:
            excel_data = exporter.export_to_excel_bytes(custom_sheets)

            st.success(f"✓ Export ready! ({len(custom_sheets)} sheets)")

            st.download_button(
                label="📥 Download Custom Export",
                data=excel_data,
                file_name=f"pinterest_custom_export_{datetime.now().strftime('%Y%m%d')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )
        else:
            st.warning("Please select at least one data type to export")

# Footer
st.divider()
st.caption(
    """
    **Export Tips:**
    - Use CSV for simple data analysis in spreadsheet applications
    - Use Excel for comprehensive reports with multiple data sets
    - JSON format is useful for programmatic access and API integration
    """
)
