"""
Export utilities for Pinterest analytics data
"""

from typing import Dict, List, Any
import pandas as pd
from datetime import datetime
from pathlib import Path
import io


class DataExporter:
    """Export Pinterest analytics data to various formats"""

    def __init__(self, output_dir: str = "exports"):
        """
        Initialize data exporter

        Args:
            output_dir: Directory to save exported files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def export_to_csv(
        self,
        data: Any,
        filename: str,
        index: bool = False,
    ) -> str:
        """
        Export data to CSV

        Args:
            data: Data to export (DataFrame, dict, or list)
            filename: Output filename
            index: Whether to include index

        Returns:
            Path to exported file
        """
        # Convert to DataFrame if needed
        if isinstance(data, dict):
            df = pd.DataFrame([data])
        elif isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, pd.DataFrame):
            df = data
        else:
            raise ValueError("Data must be dict, list, or DataFrame")

        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"{filename}_{timestamp}.csv"

        # Export
        df.to_csv(output_file, index=index)

        return str(output_file)

    def export_to_excel(
        self,
        data_sheets: Dict[str, Any],
        filename: str,
    ) -> str:
        """
        Export multiple datasets to Excel with different sheets

        Args:
            data_sheets: Dictionary mapping sheet names to data
            filename: Output filename

        Returns:
            Path to exported file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"{filename}_{timestamp}.xlsx"

        with pd.ExcelWriter(output_file, engine="xlsxwriter") as writer:
            for sheet_name, data in data_sheets.items():
                # Convert to DataFrame if needed
                if isinstance(data, dict):
                    df = pd.DataFrame([data])
                elif isinstance(data, list):
                    df = pd.DataFrame(data)
                elif isinstance(data, pd.DataFrame):
                    df = data
                else:
                    continue

                # Write to sheet
                df.to_excel(writer, sheet_name=sheet_name[:31], index=False)

                # Get workbook and worksheet
                workbook = writer.book
                worksheet = writer.sheets[sheet_name[:31]]

                # Format headers
                header_format = workbook.add_format({
                    "bold": True,
                    "bg_color": "#E60023",
                    "font_color": "white",
                    "border": 1,
                })

                # Apply header format
                for col_num, value in enumerate(df.columns.values):
                    worksheet.write(0, col_num, value, header_format)

                # Auto-adjust column widths
                for i, col in enumerate(df.columns):
                    max_length = max(
                        df[col].astype(str).apply(len).max(),
                        len(str(col)),
                    )
                    worksheet.set_column(i, i, min(max_length + 2, 50))

        return str(output_file)

    def create_investment_report(
        self,
        summary: Dict[str, Any],
        category_performance: List[Dict[str, Any]],
        search_trends: List[Dict[str, Any]],
        organic_vs_paid: Dict[str, Any],
    ) -> str:
        """
        Create comprehensive investment report in Excel

        Args:
            summary: Investment summary data
            category_performance: Category performance data
            search_trends: Search trends data
            organic_vs_paid: Organic vs paid comparison

        Returns:
            Path to report file
        """
        # Prepare data for different sheets
        sheets = {}

        # Executive Summary
        exec_summary = {
            "Generated": summary.get("generated_at", ""),
            "Monthly Views": summary.get("key_metrics", {}).get("monthly_views", 0),
            "Total Followers": summary.get("key_metrics", {}).get("follower_count", 0),
            "Total Pins": summary.get("key_metrics", {}).get("total_pins", 0),
        }
        sheets["Executive Summary"] = exec_summary

        # High-Intent Categories
        if summary.get("high_intent_categories"):
            sheets["High-Intent Categories"] = summary["high_intent_categories"]

        # Category Performance
        if category_performance:
            sheets["Category Performance"] = category_performance

        # Search Trends
        if search_trends:
            sheets["Search Trends"] = search_trends[:50]  # Top 50

        # Organic vs Paid
        if organic_vs_paid:
            ovp_data = [
                {
                    "Type": "Organic",
                    **organic_vs_paid.get("organic", {}),
                },
                {
                    "Type": "Paid",
                    **organic_vs_paid.get("paid", {}),
                },
            ]
            sheets["Organic vs Paid"] = ovp_data

        # Thesis Points
        if summary.get("thesis_points"):
            thesis_df = pd.DataFrame(
                [
                    {"Point": i + 1, "Description": point}
                    for i, point in enumerate(summary["thesis_points"])
                ]
            )
            sheets["Investment Thesis"] = thesis_df

        return self.export_to_excel(sheets, "pinterest_investment_report")

    def export_to_csv_bytes(self, data: Any) -> bytes:
        """
        Export data to CSV bytes (for Streamlit download)

        Args:
            data: Data to export

        Returns:
            CSV data as bytes
        """
        # Convert to DataFrame
        if isinstance(data, dict):
            df = pd.DataFrame([data])
        elif isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, pd.DataFrame):
            df = data
        else:
            raise ValueError("Data must be dict, list, or DataFrame")

        # Convert to CSV bytes
        return df.to_csv(index=False).encode("utf-8")

    def export_to_excel_bytes(self, data_sheets: Dict[str, Any]) -> bytes:
        """
        Export data to Excel bytes (for Streamlit download)

        Args:
            data_sheets: Dictionary mapping sheet names to data

        Returns:
            Excel data as bytes
        """
        output = io.BytesIO()

        with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
            for sheet_name, data in data_sheets.items():
                # Convert to DataFrame
                if isinstance(data, dict):
                    df = pd.DataFrame([data])
                elif isinstance(data, list):
                    df = pd.DataFrame(data)
                elif isinstance(data, pd.DataFrame):
                    df = data
                else:
                    continue

                # Write to sheet
                df.to_excel(writer, sheet_name=sheet_name[:31], index=False)

                # Format
                workbook = writer.book
                worksheet = writer.sheets[sheet_name[:31]]

                header_format = workbook.add_format({
                    "bold": True,
                    "bg_color": "#E60023",
                    "font_color": "white",
                })

                for col_num, value in enumerate(df.columns.values):
                    worksheet.write(0, col_num, value, header_format)

        return output.getvalue()


def prepare_export_data(
    data: Dict[str, Any],
    analyzer: Any,
) -> Dict[str, pd.DataFrame]:
    """
    Prepare all data for export

    Args:
        data: Raw Pinterest data
        analyzer: PinterestAnalyzer instance

    Returns:
        Dictionary of DataFrames ready for export
    """
    export_data = {}

    # Boards
    if "boards" in data:
        export_data["Boards"] = pd.DataFrame(data["boards"])

    # Pins
    if "pins" in data:
        pins_df = pd.DataFrame(data["pins"])
        # Flatten metrics
        if "metrics" in pins_df.columns:
            metrics_df = pd.json_normalize(pins_df["metrics"])
            pins_df = pd.concat([pins_df.drop("metrics", axis=1), metrics_df], axis=1)
        export_data["Pins"] = pins_df

    # Category Performance
    category_perf = analyzer.identify_high_intent_categories()
    if category_perf:
        export_data["High-Intent Categories"] = pd.DataFrame(category_perf)

    # Search Trends
    search_trends = analyzer.measure_search_commercial_intent()
    if search_trends:
        export_data["Search Trends"] = pd.DataFrame(search_trends)

    # Engagement by Industry
    industry_engagement = analyzer.calculate_engagement_rates_by_industry()
    if industry_engagement:
        export_data["Industry Engagement"] = pd.DataFrame(industry_engagement)

    # Organic vs Paid
    organic_paid = analyzer.compare_organic_vs_paid()
    if organic_paid:
        ovp_df = pd.DataFrame([
            {"Type": "Organic", **organic_paid["organic"]},
            {"Type": "Paid", **organic_paid["paid"]},
        ])
        export_data["Organic vs Paid"] = ovp_df

    # Time series data
    if "time_series" in data:
        for metric, ts_data in data["time_series"].items():
            export_data[f"TimeSeries_{metric.capitalize()}"] = pd.DataFrame(ts_data)

    return export_data
