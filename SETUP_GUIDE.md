# Pinterest Analytics Dashboard - Setup Guide

This guide will walk you through setting up the Pinterest Analytics Dashboard, from getting API credentials to running your first analysis.

## Table of Contents

1. [Quick Start (Demo Mode)](#quick-start-demo-mode)
2. [Getting Pinterest API Access](#getting-pinterest-api-access)
3. [Installation Steps](#installation-steps)
4. [Configuration](#configuration)
5. [First Run](#first-run)
6. [Using the Dashboard](#using-the-dashboard)
7. [Troubleshooting](#troubleshooting)

## Quick Start (Demo Mode)

Want to see the dashboard in action immediately? Follow these steps:

### 1. Install Python

Ensure you have Python 3.8 or higher installed:

```bash
python --version
```

If not installed, download from [python.org](https://www.python.org/downloads/)

### 2. Clone and Install

```bash
# Clone the repository
git clone <repository-url>
cd pins-3

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run in Demo Mode

```bash
# Copy environment template
cp .env.example .env

# Run the dashboard (demo mode is enabled by default)
streamlit run app.py
```

The dashboard will open at `http://localhost:8501` with sample data.

## Getting Pinterest API Access

To use real Pinterest data, you need API credentials.

### Step 1: Create a Pinterest Business Account

1. Go to [pinterest.com/business/create](https://pinterest.com/business/create)
2. Convert your personal account or create a new business account
3. Complete the business profile setup

### Step 2: Create a Pinterest App

1. Visit [developers.pinterest.com](https://developers.pinterest.com)
2. Click "My Apps" in the top navigation
3. Click "Create App" or "Connect App"
4. Fill in the app details:
   - **App Name**: "Pinterest Analytics Dashboard"
   - **Description**: "Analytics dashboard for investment analysis"
   - **App Website**: Your website or localhost
   - **Redirect URI**: `http://localhost:8501/callback`

5. Click "Create" and note your:
   - **App ID**
   - **App Secret** (keep this confidential)

### Step 3: Configure Scopes

Your app needs the following scopes:
- `boards:read` - Read board data
- `pins:read` - Read pin data
- `user_accounts:read` - Read account info
- `ads:read` - Read ads data (optional)

These are set when you request access tokens.

### Step 4: Generate Access Token

#### Option A: Using OAuth 2.0 Flow (Recommended)

The dashboard includes OAuth flow support:

1. Add credentials to `.env`:
```bash
PINTEREST_APP_ID=your_app_id
PINTEREST_APP_SECRET=your_app_secret
PINTEREST_REDIRECT_URI=http://localhost:8501/callback
DEMO_MODE=false
```

2. Run the dashboard:
```bash
streamlit run app.py
```

3. Click "Authenticate with Pinterest" in the sidebar
4. Follow the OAuth flow to authorize
5. Your token will be saved automatically

#### Option B: Manual Token Generation

1. Visit Pinterest's OAuth authorization URL:
```
https://www.pinterest.com/oauth/?client_id=YOUR_APP_ID&redirect_uri=YOUR_REDIRECT_URI&response_type=code&scope=boards:read,pins:read,user_accounts:read
```

2. Authorize the app and copy the authorization code from the redirect URL

3. Exchange code for token using curl:
```bash
curl -X POST https://api.pinterest.com/v5/oauth/token \
  -u "APP_ID:APP_SECRET" \
  -d "grant_type=authorization_code&code=YOUR_CODE&redirect_uri=YOUR_REDIRECT_URI"
```

4. Add the access token to `.env`:
```bash
PINTEREST_ACCESS_TOKEN=your_access_token_here
```

### Step 5: Verify Access

Run the dashboard and check if data loads successfully. If you see "Failed to authenticate", review your credentials.

## Installation Steps

### For Windows

```powershell
# Install Python from python.org
# Download: https://www.python.org/downloads/

# Clone repository
git clone <repository-url>
cd pins-3

# Create virtual environment
python -m venv venv

# Activate
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy and configure .env
copy .env.example .env
notepad .env

# Run
streamlit run app.py
```

### For macOS

```bash
# Install Python (if not installed)
brew install python@3.9

# Clone repository
git clone <repository-url>
cd pins-3

# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy and configure .env
cp .env.example .env
nano .env

# Run
streamlit run app.py
```

### For Linux

```bash
# Install Python (if not installed)
sudo apt update
sudo apt install python3.9 python3.9-venv python3-pip

# Clone repository
git clone <repository-url>
cd pins-3

# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy and configure .env
cp .env.example .env
nano .env

# Run
streamlit run app.py
```

## Configuration

### Environment Variables

Edit your `.env` file:

```bash
# Demo Mode (set to false for live API)
DEMO_MODE=true

# Pinterest API Credentials
PINTEREST_APP_ID=1234567
PINTEREST_APP_SECRET=your_secret_key_here
PINTEREST_ACCESS_TOKEN=pina_XXXXXXXXXXXXXX

# OAuth Settings
PINTEREST_REDIRECT_URI=http://localhost:8501/callback
```

### Advanced Configuration

You can customize various settings in the code:

**Rate Limiting** (`src/api/auth.py`):
```python
RateLimiter(calls_per_minute=200)  # Adjust as needed
```

**Sample Data** (`src/data/sample_generator.py`):
```python
SampleDataGenerator(seed=42)  # Change seed for different data
```

**Date Ranges** (`src/api/client.py`):
```python
client.get_date_range(days_back=90)  # Adjust analysis period
```

## First Run

### 1. Start the Dashboard

```bash
streamlit run app.py
```

### 2. Verify Demo Mode

If using demo mode, you should see:
- "🎭 Demo Mode Active" banner
- Sample data loaded immediately
- All features working with synthetic data

### 3. Test Features

Navigate through the tabs:
- **Overview**: Check metrics display
- **Categories**: View category analysis
- **Search Trends**: Review trending queries
- **Bonus Features**: Test ML predictions
- **Export Data**: Download sample reports

### 4. Switch to Live Mode

1. Turn off demo mode in sidebar or `.env`:
```bash
DEMO_MODE=false
```

2. Ensure API credentials are configured
3. Click "Refresh Data"
4. Verify real data loads successfully

## Using the Dashboard

### Overview Tab

**Key Metrics Cards**
- Monthly views with growth rate
- Follower count and trends
- Pin and board counts

**Time Series Charts**
- Impressions over time
- Saves trend
- Engagement patterns

**Trend Analysis**
- Growth rates by metric
- Direction indicators
- Statistical summaries

### Categories Tab

**High-Intent Categories**
- Commercial score (1-10)
- Engagement rates
- Investment recommendations

**Performance Charts**
- Engagement by category
- Impressions comparison
- Commercial score radar

**Industry Benchmarks**
- Average rates by industry
- Comparative analysis
- Quality scores

### Search Trends Tab

**Commercial Intent Analysis**
- Priority search opportunities
- Intent scoring
- Value score calculation

**Trend Visualization**
- Volume vs growth scatter
- Commercial intent color coding
- Interactive tooltips

**Recommendations**
- Target queries
- Growth opportunities
- Seasonal trends

### Organic vs Paid Tab

**Performance Comparison**
- Side-by-side metrics
- Cost analysis
- ROI calculations

**Strategy Recommendations**
- Budget split suggestions
- Efficiency comparisons
- Optimization tips

### Audience Tab

**Demographics**
- Age group distribution
- Gender breakdown
- Device usage

**Geographic Data**
- Top locations
- Regional performance
- Market insights

### Investment Thesis Tab

**Automated Summary**
- Key thesis points
- Growth metrics
- Opportunities

**Export Options**
- JSON summary
- Excel report
- Presentation-ready data

## Bonus Features

### Visual Search Demo

1. Navigate to "Bonus Features" page
2. Upload an image (any image in demo mode)
3. Click "Find Similar Pins"
4. Review similar products and features detected

### Trending Tracker

1. Select time period (7, 14, or 30 days)
2. View trending products by score
3. Check trending categories
4. Review seasonal recommendations

### Performance Predictor

1. Select category and content type
2. Choose promoted/organic
3. Click "Predict Performance"
4. Review predicted engagement rate
5. Read optimization recommendations

### Engagement Calculator

1. Enter your metrics (impressions, saves, clicks)
2. Select category for benchmarking
3. Click "Calculate"
4. Compare to industry standards
5. Interpret performance rating

## Exporting Data

### Quick Exports

1. Go to "Export Data" page
2. Click download button for desired dataset
3. CSV file downloads immediately

### Comprehensive Export

1. Review what will be exported
2. Select options (raw data, charts, etc.)
3. Click "Generate Excel Report"
4. Download multi-sheet Excel file

### Investment Report

1. Review report preview
2. Choose format (Excel or JSON)
3. Click "Generate Investment Report"
4. Use in presentations and pitch decks

### Custom Export

1. Check desired datasets
2. Click "Export Selected Data"
3. Download customized Excel file

## Troubleshooting

### Dashboard Won't Start

**Error: `ModuleNotFoundError`**
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

**Error: `Permission denied`**
```bash
# Solution: Use correct Python path
python -m streamlit run app.py
```

### API Issues

**"Not authenticated"**
- Check `.env` credentials
- Verify access token is valid
- Try regenerating token

**"Rate limit exceeded"**
- Wait a few minutes
- Application auto-retries
- Reduce data fetch size

**"403 Forbidden"**
- Check API scopes
- Verify business account
- Review app permissions

### Data Issues

**"No data displayed"**
- Enable demo mode temporarily
- Check API response in terminal
- Verify date ranges

**"Empty charts"**
- Ensure sufficient data exists
- Check date range settings
- Review filter criteria

### Performance Issues

**Dashboard is slow**
- Reduce date range
- Enable caching
- Close unused tabs
- Clear browser cache

**High memory usage**
- Restart Streamlit
- Reduce data size
- Clear exports folder

## Best Practices

### For Investment Analysis

1. **Start with Demo Mode** - Understand features before getting API access
2. **Use 90-day ranges** - Get statistically significant trends
3. **Export regularly** - Save data for presentations
4. **Focus on high-intent** - Prioritize categories with commercial potential
5. **Track trends** - Monitor week-over-week changes

### For Presentations

1. **Generate Excel reports** - Professional format for stakeholders
2. **Include thesis points** - Auto-generated insights
3. **Use visualizations** - Export charts for slides
4. **Highlight growth** - Show trend direction
5. **Compare benchmarks** - Show vs industry standards

### For Development

1. **Use version control** - Git commit regularly
2. **Test with demo data** - Verify changes work
3. **Update documentation** - Keep README current
4. **Add tests** - Ensure reliability
5. **Monitor API limits** - Respect rate limits

## Next Steps

1. ✅ Complete setup
2. ✅ Run in demo mode
3. ✅ Get API credentials
4. ✅ Switch to live data
5. ✅ Explore all features
6. ✅ Export first report
7. ✅ Analyze results
8. ✅ Prepare presentation

## Support

**Common Resources:**
- [Pinterest API Docs](https://developers.pinterest.com/docs/api/v5/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [Python Docs](https://docs.python.org/3/)

**Need Help?**
- Review error messages carefully
- Check the terminal output
- Try demo mode to isolate issues
- Review this guide thoroughly

---

**Congratulations!** You're now ready to use the Pinterest Analytics Dashboard for investment analysis. Start with demo mode, then switch to live data when ready.
