"""
Bonus Features Page
Visual Search, Trending Tracker, Performance Predictor
"""

import sys
from pathlib import Path

import streamlit as st
import pandas as pd

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from utils.bonus_features import (
    VisualSearchDemo,
    TrendingTracker,
    EngagementPredictor,
    EngagementRateCalculator,
)
from data.sample_generator import SampleDataGenerator

st.set_page_config(
    page_title="Bonus Features - Pinterest Analytics",
    page_icon="🎯",
    layout="wide",
)

st.title("🎯 Bonus Features")

# Load demo data
@st.cache_data
def load_data():
    generator = SampleDataGenerator(seed=42)
    return generator.generate_full_dataset()


data = load_data()

# Create tabs for different features
tabs = st.tabs([
    "🔍 Visual Search Demo",
    "📈 Trending Tracker",
    "🎯 Performance Predictor",
    "📊 Engagement Calculator",
])

# Tab 1: Visual Search Demo
with tabs[0]:
    st.header("Visual Search Demo")

    st.info(
        """
        **Visual Search API** allows you to find similar products and pins based on
        image similarity. This is a demo showing how it would work with real API access.
        """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Upload Image")

        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=["jpg", "jpeg", "png"],
            help="In demo mode, this returns sample results",
        )

        if uploaded_file is not None:
            st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

        num_results = st.slider("Number of Results", 1, 10, 5)

        if st.button("Find Similar Pins", type="primary", use_container_width=True):
            with st.spinner("Searching for similar pins..."):
                # Get similar pins
                similar_pins = VisualSearchDemo.find_similar_pins(limit=num_results)

                # Extract visual features
                if uploaded_file:
                    features = VisualSearchDemo.extract_visual_features(
                        str(uploaded_file.name)
                    )
                else:
                    features = VisualSearchDemo.extract_visual_features("demo")

                # Store in session state
                st.session_state["similar_pins"] = similar_pins
                st.session_state["visual_features"] = features

    with col2:
        st.subheader("Results")

        if "similar_pins" in st.session_state:
            similar_pins = st.session_state["similar_pins"]
            features = st.session_state["visual_features"]

            # Display visual features
            st.write("**Detected Features:**")
            col_a, col_b, col_c = st.columns(3)

            with col_a:
                st.write("**Dominant Colors:**")
                for color in features["dominant_colors"]:
                    st.markdown(
                        f'<div style="background-color: {color}; '
                        f'width: 50px; height: 30px; margin: 5px;"></div>',
                        unsafe_allow_html=True,
                    )

            with col_b:
                st.write("**Detected Objects:**")
                for obj in features["detected_objects"]:
                    st.write(f"- {obj}")

            with col_c:
                st.write("**Style Tags:**")
                for tag in features["style_tags"]:
                    st.write(f"- {tag}")

            st.divider()

            # Display similar pins
            st.write("**Similar Pins Found:**")

            for i, pin in enumerate(similar_pins, 1):
                with st.expander(
                    f"{i}. {pin['title']} - "
                    f"Similarity: {pin['similarity_score']:.0%}"
                ):
                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric("Category", pin["category"])

                    with col2:
                        st.metric("Price Range", pin["price_range"])

                    with col3:
                        st.metric("Similarity", f"{pin['similarity_score']:.0%}")
        else:
            st.info("Upload an image and click 'Find Similar Pins' to see results")

# Tab 2: Trending Tracker
with tabs[1]:
    st.header("Trending Products & Categories Tracker")

    # Initialize tracker
    tracker = TrendingTracker(data.get("pins", []))

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Trending Products")

        days = st.selectbox("Time Period", [7, 14, 30], index=0)

        trending_products = tracker.get_trending_products(days=days)

        if trending_products:
            for product in trending_products[:10]:
                with st.container():
                    st.markdown(f"**{product['title']}**")
                    col_a, col_b, col_c = st.columns(3)

                    with col_a:
                        st.metric("Trending Score", f"{product['trending_score']:.1f}")

                    with col_b:
                        st.metric(
                            "Engagement",
                            f"{product['engagement_rate']:.2%}",
                        )

                    with col_c:
                        st.metric("Saves", f"{product['saves']:,}")

                    st.caption(
                        f"Category: {product['category']} | "
                        f"Type: {product['content_type']} | "
                        f"Age: {product['days_old']} days"
                    )
                    st.divider()
        else:
            st.info("No trending products found for this period")

    with col2:
        st.subheader("Trending Categories")

        trending_categories = tracker.get_trending_categories(days=days)

        if trending_categories:
            # Create bar chart
            cat_df = pd.DataFrame(trending_categories)

            st.bar_chart(
                cat_df.set_index("category")["momentum_score"],
                use_container_width=True,
            )

            # Table
            st.dataframe(
                cat_df,
                use_container_width=True,
                hide_index=True,
            )

    st.divider()

    # Seasonal trends
    st.subheader("Seasonal Trends")

    seasonal = tracker.detect_seasonal_trends()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            f"**Current Month**\n\n"
            f"Seasonal categories:\n"
            + "\n".join(f"- {cat}" for cat in seasonal["current_seasonal_categories"])
        )

    with col2:
        st.success(
            f"**Next Month**\n\n"
            f"Prepare for:\n"
            + "\n".join(f"- {cat}" for cat in seasonal["upcoming_seasonal_categories"])
        )

    with col3:
        st.warning(f"**Recommendation**\n\n{seasonal['recommendation']}")

# Tab 3: Performance Predictor
with tabs[2]:
    st.header("Pin Performance Predictor")

    st.info(
        """
        Predict how a pin will perform based on its metadata using machine learning.
        Trained on historical pin performance data.
        """
    )

    # Initialize predictor
    predictor = EngagementPredictor(data.get("pins", []))

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Pin Configuration")

        category = st.selectbox(
            "Category",
            [
                "Fashion & Style",
                "Home Decor",
                "Food & Recipes",
                "Beauty & Skincare",
                "DIY & Crafts",
                "Wedding Planning",
                "Technology & Gadgets",
                "Travel",
            ],
        )

        content_type = st.selectbox(
            "Content Type",
            ["Image Pin", "Video Pin", "Idea Pin", "Product Pin", "Collection Pin"],
        )

        is_promoted = st.checkbox("Will be promoted (paid ad)")

        if st.button("Predict Performance", type="primary", use_container_width=True):
            prediction = predictor.predict_engagement(
                category=category,
                content_type=content_type,
                is_promoted=is_promoted,
            )

            st.session_state["prediction"] = prediction

    with col2:
        st.subheader("Prediction Results")

        if "prediction" in st.session_state:
            pred = st.session_state["prediction"]

            # Main prediction
            col_a, col_b = st.columns(2)

            with col_a:
                st.metric(
                    "Predicted Engagement Rate",
                    f"{pred['predicted_engagement_rate']:.2%}",
                )

                st.caption(
                    f"Confidence Interval: "
                    f"{pred['confidence_interval']['lower']:.2%} - "
                    f"{pred['confidence_interval']['upper']:.2%}"
                )

            with col_b:
                performance = pred["expected_performance"]

                if performance == "Excellent":
                    st.success(f"**Expected Performance:** {performance}")
                elif performance == "Good":
                    st.info(f"**Expected Performance:** {performance}")
                elif performance == "Average":
                    st.warning(f"**Expected Performance:** {performance}")
                else:
                    st.error(f"**Expected Performance:** {performance}")

            # Insights
            st.divider()
            st.subheader("Insights")

            for insight in pred["insights"]:
                st.write(f"- {insight}")

            # Optimization recommendations
            if pred["predicted_engagement_rate"] < 0.04:
                st.divider()
                st.subheader("Optimization Recommendations")

                recommendations = predictor.get_optimization_recommendations(
                    pred["predicted_engagement_rate"],
                    category,
                )

                for rec in recommendations:
                    st.write(f"✓ {rec}")

        else:
            st.info("Configure your pin and click 'Predict Performance' to see results")

# Tab 4: Engagement Calculator
with tabs[3]:
    st.header("Engagement Rate Calculator")

    st.info(
        """
        Calculate engagement metrics and benchmark against industry standards.
        """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Enter Metrics")

        impressions = st.number_input("Impressions", min_value=0, value=10000, step=100)
        saves = st.number_input("Saves", min_value=0, value=300, step=10)
        clicks = st.number_input("Clicks", min_value=0, value=150, step=10)

        category = st.selectbox(
            "Category (for benchmarking)",
            [
                "Fashion & Style",
                "Home Decor",
                "Food & Recipes",
                "Beauty & Skincare",
                "DIY & Crafts",
                "Wedding Planning",
                "Technology & Gadgets",
                "Travel",
            ],
            key="calc_category",
        )

        if st.button("Calculate", type="primary", use_container_width=True):
            calculator = EngagementRateCalculator()

            # Calculate rates
            engagement_rate = calculator.calculate_engagement_rate(
                saves, clicks, impressions
            )
            save_rate = calculator.calculate_save_rate(saves, impressions)
            ctr = calculator.calculate_ctr(clicks, impressions)

            # Benchmark
            benchmark = calculator.benchmark_performance(engagement_rate, category)

            st.session_state["calc_results"] = {
                "engagement_rate": engagement_rate,
                "save_rate": save_rate,
                "ctr": ctr,
                "benchmark": benchmark,
            }

    with col2:
        st.subheader("Results")

        if "calc_results" in st.session_state:
            results = st.session_state["calc_results"]

            # Metrics
            col_a, col_b, col_c = st.columns(3)

            with col_a:
                st.metric("Engagement Rate", f"{results['engagement_rate']:.2%}")

            with col_b:
                st.metric("Save Rate", f"{results['save_rate']:.2%}")

            with col_c:
                st.metric("Click-Through Rate", f"{results['ctr']:.2%}")

            # Benchmark comparison
            st.divider()
            st.subheader("Benchmark Comparison")

            benchmark = results["benchmark"]

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Your Rate", f"{benchmark['your_rate']:.2%}")
                st.metric(
                    "Category Benchmark",
                    f"{benchmark['category_benchmark']:.2%}",
                )

            with col2:
                perf = benchmark["performance_vs_benchmark"]
                st.metric(
                    "vs Benchmark",
                    f"{perf:+.1%}",
                    delta=f"{perf:+.1%}",
                )

                rating = benchmark["rating"]
                if "Excellent" in rating:
                    st.success(rating)
                elif "Good" in rating:
                    st.info(rating)
                elif "Average" in rating:
                    st.warning(rating)
                else:
                    st.error(rating)

        else:
            st.info("Enter your metrics and click 'Calculate' to see results")

# Footer
st.divider()
st.caption(
    """
    **Note:** These bonus features demonstrate capabilities that would be available
    with full Pinterest API access. In demo mode, sample data is used for illustration.
    """
)
