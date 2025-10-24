"""
Bonus Features: Visual Search, Trending Tracker, Performance Predictor
"""

from typing import Dict, List, Any, Optional, Tuple
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import pandas as pd
from datetime import datetime, timedelta


class VisualSearchDemo:
    """Demo for Pinterest Visual Search API functionality"""

    SAMPLE_SIMILAR_PINS = [
        {
            "id": "visual_1",
            "title": "Similar Style Product",
            "similarity_score": 0.95,
            "category": "Fashion & Style",
            "price_range": "$50-$100",
        },
        {
            "id": "visual_2",
            "title": "Related Design",
            "similarity_score": 0.89,
            "category": "Home Decor",
            "price_range": "$30-$80",
        },
        {
            "id": "visual_3",
            "title": "Matching Color Palette",
            "similarity_score": 0.85,
            "category": "Fashion & Style",
            "price_range": "$40-$90",
        },
        {
            "id": "visual_4",
            "title": "Similar Pattern",
            "similarity_score": 0.82,
            "category": "Home Decor",
            "price_range": "$25-$60",
        },
        {
            "id": "visual_5",
            "title": "Comparable Style",
            "similarity_score": 0.78,
            "category": "Fashion & Style",
            "price_range": "$60-$120",
        },
    ]

    @staticmethod
    def find_similar_pins(
        image_url: Optional[str] = None,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        """
        Demo function to find visually similar pins

        Args:
            image_url: URL of image to search (not used in demo)
            limit: Number of results to return

        Returns:
            List of similar pins
        """
        # In real implementation, this would call Pinterest Visual Search API
        # For demo, return sample data
        return VisualSearchDemo.SAMPLE_SIMILAR_PINS[:limit]

    @staticmethod
    def extract_visual_features(image_url: str) -> Dict[str, Any]:
        """
        Demo function to extract visual features from image

        Args:
            image_url: URL of image

        Returns:
            Dictionary of visual features
        """
        # In real implementation, this would use Pinterest's visual understanding
        return {
            "dominant_colors": ["#E60023", "#FFFFFF", "#000000"],
            "detected_objects": ["clothing", "accessories", "shoes"],
            "style_tags": ["modern", "minimalist", "casual"],
            "category_predictions": {
                "Fashion & Style": 0.85,
                "Home Decor": 0.10,
                "Beauty": 0.05,
            },
        }


class TrendingTracker:
    """Track and analyze trending products and categories"""

    def __init__(self, pins_data: List[Dict[str, Any]]):
        """
        Initialize trending tracker

        Args:
            pins_data: List of pin dictionaries
        """
        self.pins_df = pd.DataFrame(pins_data)
        if not self.pins_df.empty and "metrics" in self.pins_df.columns:
            metrics_df = pd.json_normalize(self.pins_df["metrics"])
            self.pins_df = pd.concat([self.pins_df, metrics_df], axis=1)

    def get_trending_products(
        self,
        days: int = 7,
        min_growth: float = 0.5,
    ) -> List[Dict[str, Any]]:
        """
        Identify trending products/pins

        Args:
            days: Number of days to consider
            min_growth: Minimum growth rate to be considered trending

        Returns:
            List of trending products
        """
        if self.pins_df.empty:
            return []

        # Convert created_at to datetime
        self.pins_df["created_at"] = pd.to_datetime(self.pins_df["created_at"])

        # Filter recent pins
        cutoff_date = datetime.now() - timedelta(days=days)
        recent_pins = self.pins_df[self.pins_df["created_at"] >= cutoff_date]

        # Calculate trending score
        trending_pins = []

        for _, pin in recent_pins.iterrows():
            engagement_rate = pin.get("engagement_rate", 0)
            impressions = pin.get("impressions", 0)
            saves = pin.get("saves", 0)

            # Trending score based on engagement and virality
            trending_score = (
                engagement_rate * 100 + (saves / max(impressions, 1)) * 1000
            )

            if trending_score > 5:  # Threshold for trending
                trending_pins.append({
                    "title": pin["title"],
                    "category": pin["category"],
                    "content_type": pin["content_type"],
                    "engagement_rate": engagement_rate,
                    "impressions": impressions,
                    "saves": saves,
                    "trending_score": round(trending_score, 2),
                    "days_old": (datetime.now() - pin["created_at"]).days,
                })

        # Sort by trending score
        trending_pins.sort(key=lambda x: x["trending_score"], reverse=True)

        return trending_pins

    def get_trending_categories(self, days: int = 30) -> List[Dict[str, Any]]:
        """
        Identify trending categories

        Args:
            days: Number of days to analyze

        Returns:
            List of trending categories
        """
        if self.pins_df.empty:
            return []

        cutoff_date = datetime.now() - timedelta(days=days)
        recent_pins = self.pins_df[
            pd.to_datetime(self.pins_df["created_at"]) >= cutoff_date
        ]

        # Group by category
        category_stats = (
            recent_pins.groupby("category")
            .agg({
                "impressions": "sum",
                "saves": "sum",
                "clicks": "sum",
                "engagement_rate": "mean",
            })
            .reset_index()
        )

        trending_categories = []

        for _, cat in category_stats.iterrows():
            total_engagement = cat["saves"] + cat["clicks"]

            trending_categories.append({
                "category": cat["category"],
                "total_impressions": int(cat["impressions"]),
                "total_engagement": int(total_engagement),
                "avg_engagement_rate": round(cat["engagement_rate"], 4),
                "momentum_score": round(
                    (total_engagement / days) * cat["engagement_rate"] * 100, 2
                ),
            })

        # Sort by momentum score
        trending_categories.sort(key=lambda x: x["momentum_score"], reverse=True)

        return trending_categories

    def detect_seasonal_trends(self) -> Dict[str, Any]:
        """
        Detect seasonal trends in categories

        Returns:
            Dictionary of seasonal insights
        """
        # This is a simplified demo version
        current_month = datetime.now().month

        seasonal_categories = {
            1: ["Fitness & Wellness", "DIY & Crafts"],  # January
            2: ["Wedding Planning", "Home Decor"],  # February
            3: ["Fashion & Style", "Garden & Outdoor"],  # March
            4: ["Travel", "Photography"],  # April
            5: ["Wedding Planning", "Garden & Outdoor"],  # May
            6: ["Travel", "Food & Recipes"],  # June
            7: ["Travel", "Fashion & Style"],  # July
            8: ["Kids & Parenting", "Fashion & Style"],  # August
            9: ["Home Decor", "DIY & Crafts"],  # September
            10: ["Food & Recipes", "DIY & Crafts"],  # October
            11: ["Food & Recipes", "Home Decor"],  # November
            12: ["DIY & Crafts", "Food & Recipes"],  # December
        }

        upcoming_month = (current_month % 12) + 1

        return {
            "current_month": current_month,
            "current_seasonal_categories": seasonal_categories.get(current_month, []),
            "upcoming_seasonal_categories": seasonal_categories.get(upcoming_month, []),
            "recommendation": f"Focus on {', '.join(seasonal_categories.get(upcoming_month, []))} for next month",
        }


class EngagementPredictor:
    """Predict pin performance based on metadata"""

    def __init__(self, pins_data: List[Dict[str, Any]]):
        """
        Initialize performance predictor

        Args:
            pins_data: List of pin dictionaries
        """
        self.pins_df = pd.DataFrame(pins_data)
        if not self.pins_df.empty and "metrics" in self.pins_df.columns:
            metrics_df = pd.json_normalize(self.pins_df["metrics"])
            self.pins_df = pd.concat([self.pins_df, metrics_df], axis=1)

        self.model = None
        self._train_model()

    def _prepare_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Prepare features for ML model"""
        features = pd.DataFrame()

        # Category encoding (one-hot)
        category_dummies = pd.get_dummies(df["category"], prefix="cat")
        features = pd.concat([features, category_dummies], axis=1)

        # Content type encoding
        content_dummies = pd.get_dummies(df["content_type"], prefix="type")
        features = pd.concat([features, content_dummies], axis=1)

        # Is promoted
        features["is_promoted"] = df["is_promoted"].astype(int)

        # Days since creation (if available)
        if "created_at" in df.columns:
            df["created_at"] = pd.to_datetime(df["created_at"])
            features["days_old"] = (datetime.now() - df["created_at"]).dt.days

        return features

    def _train_model(self) -> None:
        """Train engagement prediction model"""
        if self.pins_df.empty or len(self.pins_df) < 10:
            return

        try:
            # Prepare features and target
            X = self._prepare_features(self.pins_df)
            y = self.pins_df["engagement_rate"]

            # Train model
            self.model = RandomForestRegressor(
                n_estimators=100,
                max_depth=10,
                random_state=42,
            )
            self.model.fit(X, y)
        except Exception as e:
            print(f"Error training model: {e}")
            self.model = None

    def predict_engagement(
        self,
        category: str,
        content_type: str,
        is_promoted: bool = False,
    ) -> Dict[str, Any]:
        """
        Predict engagement for a pin based on metadata

        Args:
            category: Pin category
            content_type: Type of content
            is_promoted: Whether pin will be promoted

        Returns:
            Dictionary with prediction and insights
        """
        # Create sample pin data
        sample_pin = pd.DataFrame(
            [{
                "category": category,
                "content_type": content_type,
                "is_promoted": is_promoted,
                "created_at": datetime.now().isoformat(),
            }]
        )

        if self.model is not None:
            try:
                # Prepare features
                X = self._prepare_features(sample_pin)

                # Ensure all training features are present
                for col in self.model.feature_names_in_:
                    if col not in X.columns:
                        X[col] = 0

                X = X[self.model.feature_names_in_]

                # Predict
                predicted_engagement = self.model.predict(X)[0]

                # Calculate confidence interval (simplified)
                std = predicted_engagement * 0.2  # 20% uncertainty
                lower = max(0, predicted_engagement - std)
                upper = min(1, predicted_engagement + std)

            except Exception as e:
                # Fallback to simple heuristic
                predicted_engagement = self._heuristic_prediction(
                    category, content_type, is_promoted
                )
                lower = predicted_engagement * 0.8
                upper = predicted_engagement * 1.2

        else:
            # Use heuristic if model not available
            predicted_engagement = self._heuristic_prediction(
                category, content_type, is_promoted
            )
            lower = predicted_engagement * 0.8
            upper = predicted_engagement * 1.2

        # Generate insights
        insights = self._generate_prediction_insights(
            category, content_type, is_promoted, predicted_engagement
        )

        return {
            "predicted_engagement_rate": round(predicted_engagement, 4),
            "confidence_interval": {
                "lower": round(lower, 4),
                "upper": round(upper, 4),
            },
            "expected_performance": self._performance_rating(predicted_engagement),
            "insights": insights,
        }

    def _heuristic_prediction(
        self,
        category: str,
        content_type: str,
        is_promoted: bool,
    ) -> float:
        """Simple heuristic for engagement prediction"""
        # Base rates by category
        category_rates = {
            "Fashion & Style": 0.045,
            "Home Decor": 0.042,
            "Beauty & Skincare": 0.040,
            "Wedding Planning": 0.048,
            "Food & Recipes": 0.035,
            "DIY & Crafts": 0.038,
            "Technology & Gadgets": 0.032,
        }

        # Content type multipliers
        content_multipliers = {
            "Video Pin": 1.3,
            "Idea Pin": 1.2,
            "Product Pin": 1.15,
            "Collection Pin": 1.1,
            "Image Pin": 1.0,
        }

        base_rate = category_rates.get(category, 0.030)
        multiplier = content_multipliers.get(content_type, 1.0)

        if is_promoted:
            multiplier *= 0.9  # Paid ads typically have slightly lower engagement

        return base_rate * multiplier

    def _performance_rating(self, engagement_rate: float) -> str:
        """Convert engagement rate to performance rating"""
        if engagement_rate >= 0.06:
            return "Excellent"
        elif engagement_rate >= 0.04:
            return "Good"
        elif engagement_rate >= 0.025:
            return "Average"
        else:
            return "Below Average"

    def _generate_prediction_insights(
        self,
        category: str,
        content_type: str,
        is_promoted: bool,
        predicted_rate: float,
    ) -> List[str]:
        """Generate insights about the prediction"""
        insights = []

        # Category insight
        if category in ["Fashion & Style", "Wedding Planning", "Beauty & Skincare"]:
            insights.append(
                f"{category} typically has high engagement due to strong commercial intent"
            )

        # Content type insight
        if content_type == "Video Pin":
            insights.append("Video pins generally receive 30% more engagement than static images")
        elif content_type == "Idea Pin":
            insights.append("Idea pins benefit from multi-page format and higher visibility")

        # Promotion insight
        if is_promoted:
            insights.append(
                "Promoted pins may have broader reach but slightly lower organic engagement"
            )
        else:
            insights.append(
                "Organic pins tend to have higher engagement from genuinely interested users"
            )

        # Performance insight
        if predicted_rate >= 0.05:
            insights.append("This configuration is expected to perform above average")
        elif predicted_rate < 0.025:
            insights.append(
                "Consider optimizing content or targeting to improve engagement"
            )

        return insights

    def get_optimization_recommendations(
        self,
        current_engagement: float,
        category: str,
    ) -> List[str]:
        """
        Get recommendations to improve engagement

        Args:
            current_engagement: Current engagement rate
            category: Pin category

        Returns:
            List of recommendations
        """
        recommendations = []

        # Compare to category average
        if hasattr(self, "pins_df") and not self.pins_df.empty:
            category_avg = self.pins_df[
                self.pins_df["category"] == category
            ]["engagement_rate"].mean()

            if current_engagement < category_avg:
                recommendations.append(
                    f"Your engagement is below category average ({category_avg:.2%}). "
                    "Consider improving visual quality and descriptions."
                )

        # General recommendations
        if current_engagement < 0.03:
            recommendations.extend([
                "Try using Video or Idea Pins for higher engagement",
                "Optimize pin titles with relevant keywords",
                "Post during peak hours (evenings and weekends)",
                "Use high-quality, vertical images (2:3 aspect ratio)",
            ])

        recommendations.append(
            "A/B test different content types to find what resonates with your audience"
        )

        return recommendations


class EngagementRateCalculator:
    """Calculate and analyze engagement rates"""

    @staticmethod
    def calculate_engagement_rate(
        saves: int,
        clicks: int,
        impressions: int,
    ) -> float:
        """
        Calculate engagement rate

        Args:
            saves: Number of saves
            clicks: Number of clicks
            impressions: Number of impressions

        Returns:
            Engagement rate
        """
        if impressions == 0:
            return 0.0

        return (saves + clicks) / impressions

    @staticmethod
    def calculate_save_rate(saves: int, impressions: int) -> float:
        """Calculate save rate"""
        if impressions == 0:
            return 0.0
        return saves / impressions

    @staticmethod
    def calculate_ctr(clicks: int, impressions: int) -> float:
        """Calculate click-through rate"""
        if impressions == 0:
            return 0.0
        return clicks / impressions

    @staticmethod
    def benchmark_performance(
        engagement_rate: float,
        category: str,
    ) -> Dict[str, Any]:
        """
        Benchmark performance against industry standards

        Args:
            engagement_rate: Current engagement rate
            category: Pin category

        Returns:
            Benchmark comparison
        """
        # Industry benchmarks (approximate)
        benchmarks = {
            "Fashion & Style": 0.045,
            "Home Decor": 0.042,
            "Beauty & Skincare": 0.040,
            "Wedding Planning": 0.048,
            "Food & Recipes": 0.035,
            "DIY & Crafts": 0.038,
            "Technology & Gadgets": 0.032,
        }

        category_benchmark = benchmarks.get(category, 0.035)
        performance_vs_benchmark = (
            (engagement_rate - category_benchmark) / category_benchmark
        )

        if performance_vs_benchmark >= 0.2:
            rating = "Excellent - Significantly above benchmark"
        elif performance_vs_benchmark >= 0:
            rating = "Good - Above benchmark"
        elif performance_vs_benchmark >= -0.2:
            rating = "Average - Near benchmark"
        else:
            rating = "Below Average - Below benchmark"

        return {
            "your_rate": engagement_rate,
            "category_benchmark": category_benchmark,
            "performance_vs_benchmark": performance_vs_benchmark,
            "rating": rating,
        }
