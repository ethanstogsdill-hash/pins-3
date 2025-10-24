"""
Sample Data Generator for Demo Mode
Generates realistic Pinterest data for demonstration
"""

import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
import numpy as np


class SampleDataGenerator:
    """Generate sample Pinterest data for demo mode"""

    CATEGORIES = [
        "Fashion & Style",
        "Home Decor",
        "Food & Recipes",
        "Beauty & Skincare",
        "DIY & Crafts",
        "Fitness & Wellness",
        "Travel",
        "Wedding Planning",
        "Art & Design",
        "Technology & Gadgets",
        "Kids & Parenting",
        "Pets",
        "Business & Finance",
        "Photography",
        "Garden & Outdoor",
    ]

    HIGH_INTENT_CATEGORIES = [
        "Fashion & Style",
        "Home Decor",
        "Beauty & Skincare",
        "Wedding Planning",
        "Technology & Gadgets",
    ]

    CONTENT_TYPES = [
        "Image Pin",
        "Video Pin",
        "Idea Pin",
        "Product Pin",
        "Collection Pin",
    ]

    SEARCH_QUERIES = {
        "Fashion & Style": [
            "summer outfits 2024",
            "minimalist wardrobe",
            "business casual women",
            "sustainable fashion brands",
            "capsule wardrobe essentials",
        ],
        "Home Decor": [
            "modern farmhouse decor",
            "small apartment ideas",
            "boho bedroom aesthetic",
            "kitchen organization hacks",
            "living room makeover",
        ],
        "Food & Recipes": [
            "easy weeknight dinners",
            "meal prep ideas",
            "healthy breakfast recipes",
            "one pot meals",
            "summer cocktails",
        ],
        "Beauty & Skincare": [
            "skincare routine for beginners",
            "natural makeup looks",
            "anti-aging products",
            "korean skincare",
            "hair care tips",
        ],
        "Wedding Planning": [
            "rustic wedding ideas",
            "small wedding venues",
            "wedding dress styles",
            "diy wedding decorations",
            "destination wedding locations",
        ],
    }

    def __init__(self, seed: int = 42):
        """
        Initialize sample data generator

        Args:
            seed: Random seed for reproducibility
        """
        random.seed(seed)
        np.random.seed(seed)

    def generate_user_account(self) -> Dict[str, Any]:
        """Generate sample user account data"""
        return {
            "username": "demo_creator",
            "account_type": "BUSINESS",
            "profile_image": "https://i.pinimg.com/avatars/demo_creator.jpg",
            "website_url": "https://www.example.com",
            "follower_count": random.randint(5000, 50000),
            "following_count": random.randint(100, 1000),
            "board_count": random.randint(10, 50),
            "pin_count": random.randint(500, 5000),
            "monthly_views": random.randint(50000, 500000),
        }

    def generate_boards(self, count: int = 15) -> List[Dict[str, Any]]:
        """
        Generate sample board data

        Args:
            count: Number of boards to generate

        Returns:
            List of board dictionaries
        """
        boards = []

        for i in range(count):
            category = random.choice(self.CATEGORIES)
            follower_count = random.randint(100, 10000)
            pin_count = random.randint(50, 500)

            boards.append({
                "id": f"board_{i}",
                "name": f"{category} Inspiration",
                "description": f"Curated collection of {category.lower()} ideas",
                "category": category,
                "follower_count": follower_count,
                "pin_count": pin_count,
                "created_at": (
                    datetime.now() - timedelta(days=random.randint(30, 730))
                ).isoformat(),
            })

        return boards

    def generate_pins(
        self,
        count: int = 100,
        boards: Optional[List[Dict[str, Any]]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Generate sample pin data

        Args:
            count: Number of pins to generate
            boards: Optional list of boards to associate pins with

        Returns:
            List of pin dictionaries
        """
        if boards is None:
            boards = self.generate_boards()

        pins = []

        for i in range(count):
            board = random.choice(boards)
            category = board["category"]
            content_type = random.choice(self.CONTENT_TYPES)

            # Generate realistic engagement metrics
            impressions = random.randint(1000, 100000)
            saves = int(impressions * random.uniform(0.01, 0.05))
            clicks = int(impressions * random.uniform(0.005, 0.03))
            outbound_clicks = int(clicks * random.uniform(0.3, 0.7))

            # High-intent categories get better engagement
            if category in self.HIGH_INTENT_CATEGORIES:
                saves = int(saves * 1.5)
                outbound_clicks = int(outbound_clicks * 1.8)

            # Video pins get more engagement
            if content_type == "Video Pin":
                impressions = int(impressions * 1.3)
                engagement_rate = random.uniform(0.04, 0.08)
            else:
                engagement_rate = random.uniform(0.015, 0.045)

            pins.append({
                "id": f"pin_{i}",
                "title": f"Beautiful {category} Pin {i}",
                "description": f"Discover amazing {category.lower()} ideas and inspiration",
                "board_id": board["id"],
                "board_name": board["name"],
                "category": category,
                "content_type": content_type,
                "created_at": (
                    datetime.now() - timedelta(days=random.randint(1, 365))
                ).isoformat(),
                "metrics": {
                    "impressions": impressions,
                    "saves": saves,
                    "clicks": clicks,
                    "outbound_clicks": outbound_clicks,
                    "engagement_rate": round(engagement_rate, 4),
                },
                "is_promoted": random.random() < 0.2,  # 20% are promoted
            })

        return pins

    def generate_time_series_data(
        self,
        days: int = 90,
        metric: str = "impressions",
    ) -> List[Dict[str, Any]]:
        """
        Generate time series data for metrics

        Args:
            days: Number of days of data
            metric: Metric name

        Returns:
            List of daily metric data
        """
        data = []
        end_date = datetime.now()

        # Generate trend with some seasonality and noise
        base_value = 10000
        trend = np.linspace(0, 1, days) * 5000  # Upward trend
        seasonality = np.sin(np.linspace(0, 4 * np.pi, days)) * 2000  # Weekly pattern
        noise = np.random.normal(0, 1000, days)

        for i in range(days):
            date = end_date - timedelta(days=days - i)
            value = base_value + trend[i] + seasonality[i] + noise[i]
            value = max(0, int(value))  # Ensure non-negative

            data.append({
                "date": date.strftime("%Y-%m-%d"),
                "value": value,
                "metric": metric,
            })

        return data

    def generate_search_trends(self) -> List[Dict[str, Any]]:
        """
        Generate trending search query data

        Returns:
            List of search trend data
        """
        trends = []

        for category, queries in self.SEARCH_QUERIES.items():
            for query in queries:
                search_volume = random.randint(10000, 500000)
                growth_rate = random.uniform(-0.2, 1.5)  # -20% to +150%

                # High-intent categories have higher growth
                if category in self.HIGH_INTENT_CATEGORIES:
                    growth_rate += 0.3

                trends.append({
                    "query": query,
                    "category": category,
                    "search_volume": search_volume,
                    "growth_rate": round(growth_rate, 3),
                    "avg_engagement_rate": round(random.uniform(0.02, 0.06), 4),
                    "commercial_intent": (
                        "High" if category in self.HIGH_INTENT_CATEGORIES else "Medium"
                    ),
                })

        # Sort by search volume
        trends.sort(key=lambda x: x["search_volume"], reverse=True)

        return trends

    def generate_audience_demographics(self) -> Dict[str, Any]:
        """
        Generate audience demographic data

        Returns:
            Dictionary of demographic data
        """
        return {
            "age_groups": {
                "18-24": random.randint(10, 25),
                "25-34": random.randint(30, 45),
                "35-44": random.randint(20, 30),
                "45-54": random.randint(10, 20),
                "55+": random.randint(5, 15),
            },
            "gender": {
                "Female": random.randint(60, 80),
                "Male": random.randint(15, 35),
                "Other": random.randint(1, 5),
            },
            "top_locations": {
                "United States": random.randint(40, 60),
                "United Kingdom": random.randint(8, 15),
                "Canada": random.randint(5, 10),
                "Australia": random.randint(3, 8),
                "Germany": random.randint(2, 6),
            },
            "devices": {
                "Mobile": random.randint(65, 80),
                "Desktop": random.randint(15, 30),
                "Tablet": random.randint(3, 8),
            },
        }

    def generate_category_performance(self) -> List[Dict[str, Any]]:
        """
        Generate category performance data

        Returns:
            List of category performance data
        """
        performance = []

        for category in self.CATEGORIES:
            impressions = random.randint(50000, 500000)
            saves = int(impressions * random.uniform(0.015, 0.05))
            clicks = int(impressions * random.uniform(0.01, 0.04))
            engagement_rate = (saves + clicks) / impressions

            # High-intent categories perform better
            if category in self.HIGH_INTENT_CATEGORIES:
                engagement_rate *= 1.5
                commercial_score = random.uniform(7, 10)
            else:
                commercial_score = random.uniform(4, 7)

            performance.append({
                "category": category,
                "impressions": impressions,
                "saves": saves,
                "clicks": clicks,
                "engagement_rate": round(engagement_rate, 4),
                "avg_ctr": round(clicks / impressions, 4),
                "commercial_score": round(commercial_score, 2),
                "is_high_intent": category in self.HIGH_INTENT_CATEGORIES,
            })

        # Sort by engagement rate
        performance.sort(key=lambda x: x["engagement_rate"], reverse=True)

        return performance

    def generate_organic_vs_paid(self, days: int = 30) -> Dict[str, Any]:
        """
        Generate organic vs paid performance comparison

        Args:
            days: Number of days of data

        Returns:
            Dictionary with organic and paid metrics
        """
        organic_impressions = random.randint(100000, 500000)
        paid_impressions = random.randint(50000, 200000)

        return {
            "organic": {
                "impressions": organic_impressions,
                "saves": int(organic_impressions * random.uniform(0.025, 0.04)),
                "clicks": int(organic_impressions * random.uniform(0.015, 0.03)),
                "cost": 0,
                "engagement_rate": round(random.uniform(0.035, 0.055), 4),
            },
            "paid": {
                "impressions": paid_impressions,
                "saves": int(paid_impressions * random.uniform(0.015, 0.025)),
                "clicks": int(paid_impressions * random.uniform(0.02, 0.04)),
                "cost": round(paid_impressions * random.uniform(0.002, 0.005), 2),
                "engagement_rate": round(random.uniform(0.025, 0.045), 4),
                "avg_cpc": round(random.uniform(0.10, 0.50), 2),
            },
        }

    def generate_full_dataset(self) -> Dict[str, Any]:
        """
        Generate complete sample dataset

        Returns:
            Dictionary with all sample data
        """
        boards = self.generate_boards(15)
        pins = self.generate_pins(100, boards)

        return {
            "user_account": self.generate_user_account(),
            "boards": boards,
            "pins": pins,
            "time_series": {
                "impressions": self.generate_time_series_data(90, "impressions"),
                "saves": self.generate_time_series_data(90, "saves"),
                "clicks": self.generate_time_series_data(90, "clicks"),
            },
            "search_trends": self.generate_search_trends(),
            "audience_demographics": self.generate_audience_demographics(),
            "category_performance": self.generate_category_performance(),
            "organic_vs_paid": self.generate_organic_vs_paid(),
        }
