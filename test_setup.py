"""
Quick test to verify the setup is working correctly
Run this before starting the dashboard
"""

import sys
from pathlib import Path

def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")

    try:
        import streamlit
        print("✓ Streamlit")
    except ImportError:
        print("✗ Streamlit - Run: pip install -r requirements.txt")
        return False

    try:
        import pandas
        print("✓ Pandas")
    except ImportError:
        print("✗ Pandas")
        return False

    try:
        import plotly
        print("✓ Plotly")
    except ImportError:
        print("✗ Plotly")
        return False

    try:
        import sklearn
        print("✓ Scikit-learn")
    except ImportError:
        print("✗ Scikit-learn")
        return False

    try:
        import requests
        print("✓ Requests")
    except ImportError:
        print("✗ Requests")
        return False

    return True


def test_structure():
    """Test that project structure is correct"""
    print("\nTesting project structure...")

    required_dirs = [
        "src",
        "src/api",
        "src/data",
        "src/dashboard",
        "src/utils",
        "pages",
        "data",
        "exports",
    ]

    all_exist = True
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"✓ {dir_path}/")
        else:
            print(f"✗ {dir_path}/ - Missing!")
            all_exist = False

    return all_exist


def test_files():
    """Test that required files exist"""
    print("\nTesting required files...")

    required_files = [
        "app.py",
        "requirements.txt",
        ".env.example",
        "README.md",
        "src/api/auth.py",
        "src/api/client.py",
        "src/data/sample_generator.py",
        "src/data/analyzer.py",
        "src/utils/visualizations.py",
        "src/utils/bonus_features.py",
        "src/utils/export.py",
    ]

    all_exist = True
    for file_path in required_files:
        path = Path(file_path)
        if path.exists():
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} - Missing!")
            all_exist = False

    return all_exist


def test_env():
    """Test environment configuration"""
    print("\nTesting environment configuration...")

    env_file = Path(".env")
    env_example = Path(".env.example")

    if not env_example.exists():
        print("✗ .env.example not found")
        return False

    print("✓ .env.example exists")

    if env_file.exists():
        print("✓ .env exists")
    else:
        print("⚠ .env not found - Will be created on first run")

    return True


def test_sample_data():
    """Test that sample data generation works"""
    print("\nTesting sample data generation...")

    try:
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        from data.sample_generator import SampleDataGenerator

        generator = SampleDataGenerator(seed=42)
        data = generator.generate_full_dataset()

        if data and "pins" in data and len(data["pins"]) > 0:
            print(f"✓ Sample data generated ({len(data['pins'])} pins)")
            return True
        else:
            print("✗ Sample data generation failed")
            return False

    except Exception as e:
        print(f"✗ Error generating sample data: {e}")
        return False


def test_analyzer():
    """Test that analyzer works"""
    print("\nTesting data analyzer...")

    try:
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        from data.sample_generator import SampleDataGenerator
        from data.analyzer import PinterestAnalyzer

        generator = SampleDataGenerator(seed=42)
        data = generator.generate_full_dataset()

        analyzer = PinterestAnalyzer(data)
        high_intent = analyzer.identify_high_intent_categories()

        if high_intent and len(high_intent) > 0:
            print(f"✓ Analyzer working ({len(high_intent)} high-intent categories found)")
            return True
        else:
            print("✗ Analyzer failed")
            return False

    except Exception as e:
        print(f"✗ Error in analyzer: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("Pinterest Analytics Dashboard - Setup Test")
    print("=" * 60)
    print()

    results = []

    results.append(("Imports", test_imports()))
    results.append(("Project Structure", test_structure()))
    results.append(("Required Files", test_files()))
    results.append(("Environment Config", test_env()))
    results.append(("Sample Data", test_sample_data()))
    results.append(("Data Analyzer", test_analyzer()))

    print()
    print("=" * 60)
    print("Test Results Summary")
    print("=" * 60)

    all_passed = True
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{test_name:.<40} {status}")
        if not passed:
            all_passed = False

    print()

    if all_passed:
        print("🎉 All tests passed! You're ready to run the dashboard.")
        print()
        print("To start the dashboard, run:")
        print("  streamlit run app.py")
        print()
        print("Or use the quick start script:")
        print("  ./run.sh (macOS/Linux)")
        print("  run.bat (Windows)")
        return 0
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print()
        print("Common fixes:")
        print("  - Run: pip install -r requirements.txt")
        print("  - Ensure you're in the project directory")
        print("  - Check that all files were cloned correctly")
        return 1


if __name__ == "__main__":
    sys.exit(main())
