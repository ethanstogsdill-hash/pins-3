# Pinterest Analytics Dashboard 📌

A comprehensive analytics dashboard for Pinterest that pulls real-time data via the Pinterest API v5 to support investment thesis validation. Features include engagement metrics, trending analysis, commercial intent scoring, and ML-powered performance predictions.

## Features

### Core Analytics
- **Real-time Metrics**: Pin engagement (saves, clicks, impressions), board analytics, and user account statistics
- **Trend Analysis**: Track engagement trends over time with visual representations
- **Category Performance**: Analyze high-intent shopping categories with commercial scoring
- **Search Trends**: Identify trending queries and measure commercial intent
- **Organic vs Paid**: Compare performance and ROI between organic and paid content
- **Audience Demographics**: Age, gender, location, and device breakdowns

### Bonus Features
- **Visual Search Demo**: Find similar pins based on image similarity (demo mode)
- **Trending Tracker**: Real-time tracking of trending products and categories
- **Performance Predictor**: ML-powered predictions of pin engagement based on metadata
- **Engagement Calculator**: Calculate and benchmark engagement rates against industry standards
- **Export Functionality**: Export data to CSV/Excel for presentations and analysis

### Investment Thesis Support
- Automated identification of high-intent shopping categories
- Commercial intent scoring for search queries
- Growth trend analysis with visualizations
- Comprehensive investment summary reports
- Data export for pitch decks and presentations

## Demo Mode

The dashboard includes a **demo mode** that uses realistic sample data, allowing you to:
- Demonstrate the dashboard without API credentials
- Preview all features before getting API access
- Use in investor presentations immediately
- Test the interface and functionality

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Pinterest Developer Account (for live API access)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd pins-3
```

2. **Create a virtual environment**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
```

Edit `.env` with your Pinterest API credentials (or leave `DEMO_MODE=true` to use sample data).

### Getting Pinterest API Credentials

1. Visit [developers.pinterest.com](https://developers.pinterest.com)
2. Create a new app
3. Note your **App ID** and **App Secret**
4. Generate an **Access Token** (requires OAuth flow for production)
5. Add credentials to your `.env` file:

```bash
PINTEREST_APP_ID=your_app_id_here
PINTEREST_APP_SECRET=your_app_secret_here
PINTEREST_ACCESS_TOKEN=your_access_token_here
DEMO_MODE=false
```

### Running the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`

## Project Structure

```
pins-3/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
├── SETUP_GUIDE.md            # Detailed setup instructions
│
├── src/                       # Source code
│   ├── api/                   # Pinterest API client
│   │   ├── auth.py           # OAuth 2.0 authentication
│   │   └── client.py         # API data fetching
│   │
│   ├── data/                  # Data processing
│   │   ├── sample_generator.py  # Demo data generation
│   │   └── analyzer.py       # Analytics and insights
│   │
│   ├── dashboard/             # Dashboard components
│   │
│   └── utils/                 # Utility modules
│       ├── visualizations.py # Plotly charts
│       ├── bonus_features.py # ML predictions, trending
│       └── export.py         # Data export functionality
│
├── pages/                     # Streamlit pages
│   ├── 1_Bonus_Features.py   # Bonus features page
│   └── 2_Export_Data.py      # Data export page
│
├── data/                      # Data storage
│   └── sample_data/          # Sample data for demo mode
│
└── exports/                   # Exported files directory
```

## Usage Guide

### Dashboard Tabs

1. **Overview**: Key metrics, engagement trends, and growth analysis
2. **Categories**: High-intent category identification and performance comparison
3. **Search Trends**: Commercial intent analysis and trending queries
4. **Organic vs Paid**: Performance comparison and budget recommendations
5. **Audience**: Demographic insights and location data
6. **Investment Thesis**: Automated thesis generation and key insights

### Bonus Features

Access via the sidebar or "Bonus Features" page:

- **Visual Search**: Upload images to find similar pins (demo mode)
- **Trending Tracker**: Identify trending products and seasonal opportunities
- **Performance Predictor**: Predict engagement rates using ML
- **Engagement Calculator**: Calculate metrics and compare to benchmarks

### Exporting Data

1. Navigate to "Export Data" page
2. Choose export type:
   - **Quick Exports**: Individual datasets (CSV)
   - **Comprehensive Export**: All data in one Excel file
   - **Investment Report**: Professional report for presentations
   - **Custom Export**: Select specific datasets

## API Endpoints Used

The dashboard uses the following Pinterest API v5 endpoints:

- `/user_account` - User account information
- `/boards` - Board data and analytics
- `/pins` - Pin data and metrics
- `/user_account/analytics` - Account-level analytics
- `/boards/{board_id}/analytics` - Board-specific analytics
- `/pins/{pin_id}/analytics` - Pin-specific analytics
- `/search/pins` - Pin search
- `/user_account/analytics/top_pins` - Top performing pins
- `/user_account/analytics/audience_insights` - Demographics (business accounts)

## Rate Limiting

The application includes automatic rate limit handling:
- Respects Pinterest's rate limits (200 calls/minute)
- Automatic retry with exponential backoff
- Rate limit header monitoring
- Configurable throttling

## Data Privacy

- API credentials stored in `.env` (not committed to git)
- Access tokens saved locally in `~/.pinterest_token.json`
- No data transmitted to third parties
- All processing done locally

## Troubleshooting

### Common Issues

**"No access token available" error**
- Ensure `.env` file exists and contains valid credentials
- Or set `DEMO_MODE=true` to use sample data

**"Failed to load data from Pinterest API"**
- Check your internet connection
- Verify API credentials are correct
- Ensure your Pinterest app has the required scopes
- Try enabling Demo Mode temporarily

**Module import errors**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

**Rate limit errors**
- Application automatically handles rate limits
- Reduce the date range for analytics queries
- Wait a few minutes and try again

### Getting Help

1. Check the [Pinterest API Documentation](https://developers.pinterest.com/docs/api/v5/)
2. Review error messages in the dashboard
3. Enable Demo Mode to test functionality
4. Check the browser console for JavaScript errors

## Development

### Adding New Features

1. Create new modules in `src/` directory
2. Add new Streamlit pages in `pages/` directory
3. Update visualizations in `src/utils/visualizations.py`
4. Add exports in `src/utils/export.py`

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/

# With coverage
pytest --cov=src tests/
```

## Investment Thesis Support

The dashboard is designed to support investment analysis with:

### Key Metrics Tracked
- Monthly reach and engagement
- Category-specific performance
- Search query commercial intent
- Organic vs paid efficiency
- Trending product/category identification

### Automated Insights
- High-intent category identification
- Growth trend calculations
- Commercial score assignments
- ROI comparisons
- Budget split recommendations

### Export for Presentations
- Professional Excel reports
- Executive summary sheets
- Key thesis points
- Visual data for pitch decks

## Technologies Used

- **Python 3.8+**: Core language
- **Streamlit**: Interactive dashboard framework
- **Plotly**: Interactive visualizations
- **Pandas**: Data manipulation
- **Scikit-learn**: ML predictions
- **Requests**: API communication
- **OpenPyXL**: Excel export

## Roadmap

- [ ] Real-time dashboard updates
- [ ] Custom date range selection
- [ ] Competitor analysis
- [ ] Sentiment analysis on comments
- [ ] PDF report generation
- [ ] Email report scheduling
- [ ] Multi-account support
- [ ] Historical data storage

## License

This project is provided for educational and investment analysis purposes.

## Credits

Built for investment thesis validation and Pinterest analytics.

## Support

For questions or issues:
1. Check the documentation
2. Review the Pinterest API docs
3. Try Demo Mode to isolate API issues
4. Review error logs in the terminal

---

**Note**: This dashboard is designed for analytics and research purposes. Ensure compliance with Pinterest's API Terms of Service when using with live data.
