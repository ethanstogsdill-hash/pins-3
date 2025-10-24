"""
Visualization utilities for Pinterest analytics
"""

from typing import List, Dict, Any, Optional
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd


class PinterestVisualizer:
    """Create visualizations for Pinterest analytics"""

    COLORS = {
        "primary": "#E60023",  # Pinterest red
        "secondary": "#BD081C",
        "accent": "#FF6B6B",
        "success": "#51CF66",
        "warning": "#FFD43B",
        "info": "#339AF0",
        "background": "#F0F0F0",
    }

    @staticmethod
    def create_time_series_chart(
        data: List[Dict[str, Any]],
        title: str = "Engagement Over Time",
        y_label: str = "Value",
    ) -> go.Figure:
        """
        Create time series line chart

        Args:
            data: List of dictionaries with 'date' and 'value' keys
            title: Chart title
            y_label: Y-axis label

        Returns:
            Plotly figure
        """
        df = pd.DataFrame(data)

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=df["date"],
                y=df["value"],
                mode="lines+markers",
                name=y_label,
                line=dict(color=PinterestVisualizer.COLORS["primary"], width=2),
                marker=dict(size=4),
                fill="tozeroy",
                fillcolor=f"rgba(230, 0, 35, 0.1)",
            )
        )

        fig.update_layout(
            title=title,
            xaxis_title="Date",
            yaxis_title=y_label,
            template="plotly_white",
            hovermode="x unified",
            height=400,
        )

        return fig

    @staticmethod
    def create_category_performance_chart(
        data: List[Dict[str, Any]],
    ) -> go.Figure:
        """
        Create category performance bar chart

        Args:
            data: List of category performance dictionaries

        Returns:
            Plotly figure
        """
        df = pd.DataFrame(data)

        fig = make_subplots(
            rows=1,
            cols=2,
            subplot_titles=("Engagement Rate by Category", "Impressions by Category"),
        )

        # Engagement rate
        fig.add_trace(
            go.Bar(
                x=df["category"],
                y=df["engagement_rate"],
                name="Engagement Rate",
                marker_color=PinterestVisualizer.COLORS["primary"],
                text=df["engagement_rate"].apply(lambda x: f"{x:.2%}"),
                textposition="outside",
            ),
            row=1,
            col=1,
        )

        # Impressions
        fig.add_trace(
            go.Bar(
                x=df["category"],
                y=df["impressions"],
                name="Impressions",
                marker_color=PinterestVisualizer.COLORS["info"],
                text=df["impressions"].apply(lambda x: f"{x:,.0f}"),
                textposition="outside",
            ),
            row=1,
            col=2,
        )

        fig.update_xaxes(tickangle=-45)
        fig.update_layout(
            showlegend=False,
            template="plotly_white",
            height=500,
        )

        return fig

    @staticmethod
    def create_organic_vs_paid_chart(data: Dict[str, Any]) -> go.Figure:
        """
        Create organic vs paid comparison chart

        Args:
            data: Dictionary with organic and paid metrics

        Returns:
            Plotly figure
        """
        metrics = ["impressions", "saves", "clicks", "engagement_rate"]
        organic_values = [data["organic"].get(m, 0) for m in metrics]
        paid_values = [data["paid"].get(m, 0) for m in metrics]

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                name="Organic",
                x=metrics,
                y=organic_values,
                marker_color=PinterestVisualizer.COLORS["success"],
                text=organic_values,
                texttemplate="%{text:,.0f}",
                textposition="outside",
            )
        )

        fig.add_trace(
            go.Bar(
                name="Paid",
                x=metrics,
                y=paid_values,
                marker_color=PinterestVisualizer.COLORS["warning"],
                text=paid_values,
                texttemplate="%{text:,.0f}",
                textposition="outside",
            )
        )

        fig.update_layout(
            title="Organic vs Paid Performance",
            barmode="group",
            template="plotly_white",
            height=400,
            xaxis_title="Metric",
            yaxis_title="Value",
        )

        return fig

    @staticmethod
    def create_search_trends_chart(data: List[Dict[str, Any]]) -> go.Figure:
        """
        Create search trends bubble chart

        Args:
            data: List of search trend dictionaries

        Returns:
            Plotly figure
        """
        df = pd.DataFrame(data)

        # Limit to top 20 for readability
        df = df.head(20)

        fig = px.scatter(
            df,
            x="growth_rate",
            y="search_volume",
            size="avg_engagement_rate",
            color="commercial_intent",
            hover_name="query",
            hover_data=["category"],
            size_max=40,
            color_discrete_map={
                "High": PinterestVisualizer.COLORS["primary"],
                "Medium": PinterestVisualizer.COLORS["warning"],
                "Low": PinterestVisualizer.COLORS["info"],
            },
        )

        fig.update_layout(
            title="Search Trends: Volume vs Growth Rate",
            xaxis_title="Growth Rate",
            yaxis_title="Search Volume",
            template="plotly_white",
            height=500,
        )

        return fig

    @staticmethod
    def create_demographics_charts(data: Dict[str, Any]) -> Dict[str, go.Figure]:
        """
        Create demographic pie charts

        Args:
            data: Demographics data dictionary

        Returns:
            Dictionary of Plotly figures
        """
        figures = {}

        # Age groups
        if "age_groups" in data:
            fig_age = go.Figure(
                data=[
                    go.Pie(
                        labels=list(data["age_groups"].keys()),
                        values=list(data["age_groups"].values()),
                        marker=dict(
                            colors=[
                                PinterestVisualizer.COLORS["primary"],
                                PinterestVisualizer.COLORS["secondary"],
                                PinterestVisualizer.COLORS["accent"],
                                PinterestVisualizer.COLORS["info"],
                                PinterestVisualizer.COLORS["warning"],
                            ]
                        ),
                    )
                ]
            )
            fig_age.update_layout(
                title="Audience by Age Group",
                template="plotly_white",
                height=400,
            )
            figures["age"] = fig_age

        # Gender
        if "gender" in data:
            fig_gender = go.Figure(
                data=[
                    go.Pie(
                        labels=list(data["gender"].keys()),
                        values=list(data["gender"].values()),
                        marker=dict(
                            colors=[
                                PinterestVisualizer.COLORS["primary"],
                                PinterestVisualizer.COLORS["info"],
                                PinterestVisualizer.COLORS["warning"],
                            ]
                        ),
                    )
                ]
            )
            fig_gender.update_layout(
                title="Audience by Gender",
                template="plotly_white",
                height=400,
            )
            figures["gender"] = fig_gender

        # Devices
        if "devices" in data:
            fig_devices = go.Figure(
                data=[
                    go.Pie(
                        labels=list(data["devices"].keys()),
                        values=list(data["devices"].values()),
                        marker=dict(
                            colors=[
                                PinterestVisualizer.COLORS["primary"],
                                PinterestVisualizer.COLORS["info"],
                                PinterestVisualizer.COLORS["warning"],
                            ]
                        ),
                    )
                ]
            )
            fig_devices.update_layout(
                title="Audience by Device",
                template="plotly_white",
                height=400,
            )
            figures["devices"] = fig_devices

        return figures

    @staticmethod
    def create_engagement_rate_chart(data: List[Dict[str, Any]]) -> go.Figure:
        """
        Create engagement rate comparison chart

        Args:
            data: List of category engagement dictionaries

        Returns:
            Plotly figure
        """
        df = pd.DataFrame(data)

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=df["category"],
                y=df["engagement_rate"],
                marker_color=PinterestVisualizer.COLORS["primary"],
                text=df["engagement_rate"].apply(lambda x: f"{x:.2%}"),
                textposition="outside",
                name="Engagement Rate",
            )
        )

        fig.update_layout(
            title="Average Engagement Rate by Industry",
            xaxis_title="Category",
            yaxis_title="Engagement Rate",
            template="plotly_white",
            height=500,
            xaxis_tickangle=-45,
        )

        return fig

    @staticmethod
    def create_commercial_score_chart(data: List[Dict[str, Any]]) -> go.Figure:
        """
        Create commercial score radar chart

        Args:
            data: List of category performance dictionaries

        Returns:
            Plotly figure
        """
        df = pd.DataFrame(data).head(8)  # Top 8 categories

        fig = go.Figure()

        fig.add_trace(
            go.Scatterpolar(
                r=df["commercial_score"],
                theta=df["category"],
                fill="toself",
                name="Commercial Score",
                marker=dict(color=PinterestVisualizer.COLORS["primary"]),
            )
        )

        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
            showlegend=False,
            title="Commercial Score by Category",
            template="plotly_white",
            height=500,
        )

        return fig

    @staticmethod
    def create_content_type_distribution(pins_data: List[Dict[str, Any]]) -> go.Figure:
        """
        Create content type distribution chart

        Args:
            pins_data: List of pin dictionaries

        Returns:
            Plotly figure
        """
        df = pd.DataFrame(pins_data)

        content_counts = df["content_type"].value_counts()

        fig = go.Figure(
            data=[
                go.Pie(
                    labels=content_counts.index,
                    values=content_counts.values,
                    marker=dict(
                        colors=[
                            PinterestVisualizer.COLORS["primary"],
                            PinterestVisualizer.COLORS["secondary"],
                            PinterestVisualizer.COLORS["accent"],
                            PinterestVisualizer.COLORS["info"],
                            PinterestVisualizer.COLORS["warning"],
                        ]
                    ),
                )
            ]
        )

        fig.update_layout(
            title="Content Type Distribution",
            template="plotly_white",
            height=400,
        )

        return fig
