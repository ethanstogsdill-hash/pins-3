"""
Pinterest Data Analyzer
Analyzes Pinterest data to validate investment thesis
"""

from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
from collections import defaultdict


class PinterestAnalyzer:
    """Analyze Pinterest data for investment insights"""

    HIGH_INTENT_KEYWORDS = [
        "buy",
        "shop",
        "purchase",
        "price",
        "discount",
        "sale",
        "deal",
        "best",
        "review",
        "compare",
    ]

    def __init__(self, data: Dict[str, Any]):
        """
        Initialize analyzer with Pinterest data

        Args:
            data: Dictionary containing Pinterest data
        """
        self.data = data
        self._prepare_dataframes()

    def _prepare_dataframes(self) -> None:
        """Convert data to pandas DataFrames for analysis"""
        # Boards DataFrame
        if "boards" in self.data:
            self.boards_df = pd.DataFrame(self.data["boards"])

        # Pins DataFrame
        if "pins" in self.data:
            self.pins_df = pd.DataFrame(self.data["pins"])
            if not self.pins_df.empty and "metrics" in self.pins_df.columns:
                # Expand metrics into separate columns
                metrics_df = pd.json_normalize(self.pins_df["metrics"])
                self.pins_df = pd.concat([self.pins_df, metrics_df], axis=1)

        # Time series data
        if "time_series" in self.data:
            self.time_series_dfs = {}
            for metric, data in self.data["time_series"].items():
                df = pd.DataFrame(data)
                df["date"] = pd.to_datetime(df["date"])
                self.time_series_dfs[metric] = df

        # Category performance
        if "category_performance" in self.data:
            self.category_df = pd.DataFrame(self.data["category_performance"])

        # Search trends
        if "search_trends" in self.data:
            self.search_trends_df = pd.DataFrame(self.data["search_trends"])

    def identify_high_intent_categories(self) -> List[Dict[str, Any]]:
        """
        Identify shopping categories with high commercial intent

        Returns:
            List of high-intent categories with metrics
        """
        if not hasattr(self, "category_df") or self.category_df.empty:
            return []

        # Calculate commercial intent score
        high_intent_categories = self.category_df[
            self.category_df["is_high_intent"] == True
        ].copy()

        results = []
        for _, row in high_intent_categories.iterrows():
            results.append({
                "category": row["category"],
                "engagement_rate": row["engagement_rate"],
                "click_through_rate": row["avg_ctr"],
                "commercial_score": row["commercial_score"],
                "total_impressions": row["impressions"],
                "total_saves": row["saves"],
                "recommendation": self._get_category_recommendation(row),
            })

        return sorted(results, key=lambda x: x["commercial_score"], reverse=True)

    def _get_category_recommendation(self, category_data: pd.Series) -> str:
        """Get investment recommendation for category"""
        score = category_data["commercial_score"]

        if score >= 8:
            return "Strong Buy - High commercial intent with excellent engagement"
        elif score >= 7:
            return "Buy - Good commercial potential"
        elif score >= 5:
            return "Hold - Moderate commercial potential"
        else:
            return "Watch - Lower commercial intent"

    def analyze_engagement_trends(self, days: int = 90) -> Dict[str, Any]:
        """
        Analyze engagement trends over time

        Args:
            days: Number of days to analyze

        Returns:
            Dictionary with trend analysis
        """
        if not hasattr(self, "time_series_dfs"):
            return {}

        results = {}

        for metric, df in self.time_series_dfs.items():
            if df.empty:
                continue

            # Calculate trend metrics
            recent_data = df.tail(days)

            # Linear regression for trend
            x = np.arange(len(recent_data))
            y = recent_data["value"].values
            z = np.polyfit(x, y, 1)
            trend_slope = z[0]

            # Calculate growth rate
            first_week_avg = recent_data.head(7)["value"].mean()
            last_week_avg = recent_data.tail(7)["value"].mean()
            growth_rate = (
                (last_week_avg - first_week_avg) / first_week_avg
                if first_week_avg > 0
                else 0
            )

            # Volatility (standard deviation)
            volatility = recent_data["value"].std()

            results[metric] = {
                "average": recent_data["value"].mean(),
                "median": recent_data["value"].median(),
                "trend_slope": trend_slope,
                "growth_rate": growth_rate,
                "volatility": volatility,
                "min": recent_data["value"].min(),
                "max": recent_data["value"].max(),
                "trend_direction": "up" if trend_slope > 0 else "down",
            }

        return results

    def compare_organic_vs_paid(self) -> Dict[str, Any]:
        """
        Compare organic vs paid content performance

        Returns:
            Dictionary with comparison metrics
        """
        if "organic_vs_paid" not in self.data:
            return {}

        organic = self.data["organic_vs_paid"]["organic"]
        paid = self.data["organic_vs_paid"]["paid"]

        # Calculate ROI and efficiency metrics
        organic_efficiency = (
            organic["saves"] + organic["clicks"]
        ) / organic["impressions"]

        paid_efficiency = (paid["saves"] + paid["clicks"]) / paid["impressions"]

        paid_roi = (
            (paid["saves"] * 0.10 + paid["clicks"] * 0.05) / paid["cost"]
            if paid["cost"] > 0
            else 0
        )

        return {
            "organic": {
                **organic,
                "efficiency_score": organic_efficiency,
                "cost_per_engagement": 0,
            },
            "paid": {
                **paid,
                "efficiency_score": paid_efficiency,
                "cost_per_engagement": (
                    paid["cost"] / (paid["saves"] + paid["clicks"])
                    if (paid["saves"] + paid["clicks"]) > 0
                    else 0
                ),
                "roi": paid_roi,
            },
            "comparison": {
                "organic_advantage": organic_efficiency / paid_efficiency
                if paid_efficiency > 0
                else 0,
                "recommended_split": self._recommend_budget_split(
                    organic_efficiency, paid_efficiency, paid_roi
                ),
            },
        }

    def _recommend_budget_split(
        self,
        organic_eff: float,
        paid_eff: float,
        paid_roi: float,
    ) -> str:
        """Recommend organic vs paid budget split"""
        if paid_roi > 3:
            return "70% Paid / 30% Organic - Strong paid ROI"
        elif organic_eff > paid_eff * 1.5:
            return "80% Organic / 20% Paid - Organic performing much better"
        elif organic_eff > paid_eff:
            return "60% Organic / 40% Paid - Organic performing better"
        else:
            return "50% Organic / 50% Paid - Balanced approach"

    def measure_search_commercial_intent(self) -> List[Dict[str, Any]]:
        """
        Analyze commercial intent of search queries

        Returns:
            List of search queries with intent scores
        """
        if not hasattr(self, "search_trends_df") or self.search_trends_df.empty:
            return []

        results = []

        for _, row in self.search_trends_df.iterrows():
            query = row["query"].lower()

            # Calculate intent score based on keywords
            intent_score = sum(
                keyword in query for keyword in self.HIGH_INTENT_KEYWORDS
            )

            # Adjust score based on category
            if row.get("commercial_intent") == "High":
                intent_score += 2

            # Calculate potential value score
            value_score = (
                row["search_volume"] / 1000
                * (1 + row["growth_rate"])
                * row["avg_engagement_rate"]
                * (1 + intent_score * 0.2)
            )

            results.append({
                "query": row["query"],
                "category": row["category"],
                "search_volume": row["search_volume"],
                "growth_rate": row["growth_rate"],
                "intent_score": intent_score,
                "commercial_intent": row.get("commercial_intent", "Unknown"),
                "value_score": value_score,
                "recommendation": self._get_search_recommendation(
                    intent_score, row["growth_rate"], row["search_volume"]
                ),
            })

        return sorted(results, key=lambda x: x["value_score"], reverse=True)

    def _get_search_recommendation(
        self,
        intent_score: int,
        growth_rate: float,
        volume: int,
    ) -> str:
        """Get recommendation for search query targeting"""
        if intent_score >= 2 and growth_rate > 0.5 and volume > 100000:
            return "Priority Target - High intent, growing, large volume"
        elif intent_score >= 1 and growth_rate > 0.3:
            return "Target - Good opportunity"
        elif volume > 200000:
            return "Consider - Large volume but lower intent"
        else:
            return "Monitor - Evaluate over time"

    def calculate_engagement_rates_by_industry(self) -> List[Dict[str, Any]]:
        """
        Calculate average engagement rates by industry/category

        Returns:
            List of industry engagement metrics
        """
        if not hasattr(self, "pins_df") or self.pins_df.empty:
            return []

        # Group by category
        category_stats = (
            self.pins_df.groupby("category")
            .agg({
                "impressions": ["sum", "mean"],
                "saves": ["sum", "mean"],
                "clicks": ["sum", "mean"],
                "outbound_clicks": ["sum", "mean"],
            })
            .reset_index()
        )

        results = []

        for _, row in category_stats.iterrows():
            category = row["category"]
            total_impressions = row["impressions"]["sum"]
            total_saves = row["saves"]["sum"]
            total_clicks = row["clicks"]["sum"]
            total_outbound = row["outbound_clicks"]["sum"]

            engagement_rate = (total_saves + total_clicks) / total_impressions
            save_rate = total_saves / total_impressions
            ctr = total_clicks / total_impressions
            outbound_rate = total_outbound / total_clicks if total_clicks > 0 else 0

            results.append({
                "category": category,
                "total_impressions": int(total_impressions),
                "avg_impressions_per_pin": int(row["impressions"]["mean"]),
                "engagement_rate": round(engagement_rate, 4),
                "save_rate": round(save_rate, 4),
                "click_through_rate": round(ctr, 4),
                "outbound_click_rate": round(outbound_rate, 4),
                "quality_score": round(
                    engagement_rate * 50 + outbound_rate * 50, 2
                ),
            })

        return sorted(results, key=lambda x: x["engagement_rate"], reverse=True)

    def get_top_performing_content(
        self,
        metric: str = "engagement_rate",
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        """
        Get top performing content by metric

        Args:
            metric: Metric to sort by
            limit: Number of results

        Returns:
            List of top performing content
        """
        if not hasattr(self, "pins_df") or self.pins_df.empty:
            return []

        top_pins = self.pins_df.nlargest(limit, metric)

        results = []
        for _, pin in top_pins.iterrows():
            results.append({
                "title": pin["title"],
                "category": pin["category"],
                "content_type": pin["content_type"],
                "impressions": pin["impressions"],
                "saves": pin["saves"],
                "clicks": pin["clicks"],
                "engagement_rate": pin["engagement_rate"],
                "is_promoted": pin["is_promoted"],
            })

        return results

    def generate_investment_summary(self) -> Dict[str, Any]:
        """
        Generate comprehensive investment thesis summary

        Returns:
            Dictionary with key investment insights
        """
        summary = {
            "generated_at": datetime.now().isoformat(),
            "key_metrics": {},
            "high_intent_categories": [],
            "growth_trends": {},
            "opportunities": [],
            "risks": [],
        }

        # Key metrics
        if "user_account" in self.data:
            account = self.data["user_account"]
            summary["key_metrics"] = {
                "monthly_views": account.get("monthly_views", 0),
                "follower_count": account.get("follower_count", 0),
                "total_pins": account.get("pin_count", 0),
                "total_boards": account.get("board_count", 0),
            }

        # High-intent categories
        high_intent = self.identify_high_intent_categories()
        summary["high_intent_categories"] = high_intent[:5]

        # Growth trends
        summary["growth_trends"] = self.analyze_engagement_trends()

        # Identify opportunities
        search_intent = self.measure_search_commercial_intent()
        priority_searches = [
            s for s in search_intent if "Priority" in s["recommendation"]
        ]
        summary["opportunities"] = priority_searches[:5]

        # Organic vs Paid analysis
        organic_paid = self.compare_organic_vs_paid()
        if organic_paid:
            summary["organic_vs_paid_insight"] = organic_paid["comparison"]

        # Generate thesis points
        summary["thesis_points"] = self._generate_thesis_points(summary)

        return summary

    def _generate_thesis_points(self, summary: Dict[str, Any]) -> List[str]:
        """Generate key thesis points from analysis"""
        points = []

        # Engagement trends
        if "growth_trends" in summary:
            impressions_trend = summary["growth_trends"].get("impressions", {})
            if impressions_trend.get("growth_rate", 0) > 0.1:
                points.append(
                    f"Strong growth trajectory: {impressions_trend['growth_rate']:.1%} "
                    "increase in impressions over analysis period"
                )

        # High-intent categories
        if summary["high_intent_categories"]:
            top_category = summary["high_intent_categories"][0]
            points.append(
                f"High commercial intent in {top_category['category']} with "
                f"{top_category['engagement_rate']:.2%} engagement rate"
            )

        # Search opportunities
        if summary["opportunities"]:
            points.append(
                f"Identified {len(summary['opportunities'])} high-priority "
                "search opportunities with strong commercial intent"
            )

        # User engagement
        if summary["key_metrics"].get("monthly_views", 0) > 100000:
            points.append(
                f"Significant reach with {summary['key_metrics']['monthly_views']:,} "
                "monthly views demonstrating platform engagement"
            )

        return points
