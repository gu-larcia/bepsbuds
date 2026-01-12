# Competition Analytics Dashboard v2.0.0

A modern analytics dashboard for analyzing OSRS clan competition engagement, fatigue patterns, and cross-group benchmarking using the [WiseOldMan](https://wiseoldman.net/) API.

## Features

### 📊 Overview
- Competition health metrics at a glance
- Engagement timeline visualization
- Automatic fatigue signal detection

### 📋 Competition Browser
- Browse all competitions with sortable/filterable table
- View individual competition details
- XP gains distribution analysis

### 😴 Fatigue Analysis
- Active rate and registration rate trends
- Recovery time vs engagement analysis
- Benchmark comparison with percentile rankings
- Distribution overlays to visualize where your group stands

### ⚔️ Competition Dynamics
- Winner margin analysis with "blowout" detection
- Field concentration metrics
- Discouragement hypothesis testing
- Pattern detection for dominant winners

### 🔄 Cross-Group Comparison
- Side-by-side multi-group comparison
- Radar chart visualization
- Metric deep dives with statistical summaries

## Quick Start

### Deploy to Streamlit Cloud (Recommended)

1. Fork or clone this repository to your GitHub account
2. Go to [Streamlit Cloud](https://streamlit.io/cloud)
3. Create a new app pointing to your repository
4. Add your `WOM_API_KEY` in the Secrets section (optional but recommended)
5. Deploy!

### Local Development

```bash
# Clone the repository
git clone <your-repo-url>
cd competition_analytics

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Optional: Set up API key
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit .streamlit/secrets.toml with your API key

# Run the app
streamlit run app.py
```

## Configuration

### API Key Setup

The API key enables higher rate limits (100 req/min vs 20 req/min).

**Local Development:**
1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
2. Add your WOM API key

**Streamlit Cloud:**
1. Go to app Settings → Secrets
2. Add: `WOM_API_KEY = "your-key-here"`

### Default Groups

| Group | ID | Description |
|-------|-----|-------------|
| BepsBuds | 11625 | Primary analysis target |
| Elevated | 6940 | Benchmark (skilling-focused) |
| The Cozy Corner | 423 | Benchmark (deep history) |

You can analyze any WOM group by entering its ID in the sidebar.

## Project Structure

```
competition_analytics/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md
├── .streamlit/
│   └── secrets.toml.example
├── config/
│   ├── __init__.py
│   └── settings.py        # Configuration values
├── services/
│   ├── __init__.py
│   └── wom_client.py      # WOM API client
├── analysis/
│   ├── __init__.py
│   ├── metrics.py         # Competition metrics calculation
│   └── benchmark.py       # Cross-group benchmarking
└── ui/
    ├── __init__.py
    ├── styles.py          # CSS styling
    ├── components.py      # Reusable UI components
    ├── charts.py          # Plotly chart builders
    └── pages/
        ├── __init__.py
        ├── overview.py
        ├── browser.py
        ├── fatigue.py
        ├── dynamics.py
        └── comparison.py
```

## Key Metrics Explained

| Metric | Formula | What it measures |
|--------|---------|-----------------|
| Registration Rate | participants / group_members | Sign-up enthusiasm |
| Active Rate | gained_xp > 0 / participants | Actual engagement |
| Winner Margin | 1st_place / 2nd_place | Competition balance |
| Field Concentration | winner_xp / total_xp | XP distribution |

## Statistical Notes

With small sample sizes (n < 10 competitions):
- **No trend lines or correlations** - insufficient statistical power
- **Descriptive statistics only** - means, medians, ranges
- **Benchmarking is valid** - compare against larger distributions
- **Findings are exploratory** - hypotheses to test with more data

The dashboard clearly communicates these limitations.

## Tech Stack

- **Python 3.11+**
- **Streamlit** - Interactive dashboard framework
- **Plotly** - Data visualization
- **Pandas** - Data manipulation
- **WiseOldMan API v2** - OSRS competition data

## API Rate Limits

| Configuration | Rate Limit |
|--------------|------------|
| Without API key | 20 req/min |
| With API key | 100 req/min |

Large benchmark groups are automatically limited to 100 most recent competitions to manage API usage.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT

## Credits

- [WiseOldMan](https://wiseoldman.net/) - Competition data API
- Built with [Streamlit](https://streamlit.io/) and [Plotly](https://plotly.com/)
