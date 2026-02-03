# 🚀 How to Use the Google Ads API

## Quick Start

### 1. Run Examples Menu

```bash
uv run python examples.py
```

This interactive menu lets you:

- View all your accounts
- List campaigns
- Get performance reports
- Create new campaigns
- Pause/enable campaigns
- View keyword performance

### 2. Run Main Demo

```bash
uv run python main.py
```

Shows a quick overview of your account and campaigns.

---

## Common Tasks

### 📊 View Your Campaigns

```bash
uv run python examples.py
# Select option 2
```

### 📈 Get Performance Report

```bash
uv run python examples.py
# Select option 3
```

### ➕ Create New Campaign

```bash
uv run python examples.py
# Select option 4
```

### ⏸️ Pause/Enable Campaign

```bash
uv run python examples.py
# Select option 5
```

---

## Using the API in Your Own Scripts

### Example 1: Get All Campaigns

```python
from config import GoogleAdsConfig
from services import CampaignService

# Initialize
config = GoogleAdsConfig()
client = config.get_client()
campaign_service = CampaignService(client)

# Get campaigns
customer_id = "7971683695"  # Your customer ID
campaigns = campaign_service.list_campaigns(customer_id)

for campaign in campaigns:
    print(f"{campaign['name']}: {campaign['impressions']} impressions")
```

### Example 2: Get Performance Data

```python
from config import GoogleAdsConfig
from services import ReportService

config = GoogleAdsConfig()
client = config.get_client()
report_service = ReportService(client)

# Get last 30 days
start_date, end_date = report_service.get_last_30_days()
performance = report_service.get_campaign_performance(
    "7971683695",
    start_date,
    end_date
)

for perf in performance:
    print(f"{perf['campaign_name']}: ${perf['cost']:.2f} spent")
```

### Example 3: Create a Campaign

```python
from config import GoogleAdsConfig
from services import CampaignService

config = GoogleAdsConfig()
client = config.get_client()
campaign_service = CampaignService(client)

campaign_resource = campaign_service.create_campaign(
    customer_id="7971683695",
    campaign_name="My New Campaign",
    budget_amount_micros=50_000_000,  # $50/day
    channel_type="SEARCH"
)
print(f"Created: {campaign_resource}")
```

### Example 4: Update Campaign Status

```python
from config import GoogleAdsConfig
from services import CampaignService

config = GoogleAdsConfig()
client = config.get_client()
campaign_service = CampaignService(client)

# Pause a campaign
campaign_service.update_campaign_status(
    customer_id="7971683695",
    campaign_id="123456789",
    status="PAUSED"
)

# Enable it again
campaign_service.update_campaign_status(
    customer_id="7971683695",
    campaign_id="123456789",
    status="ENABLED"
)
```

---

## Your Account Info

**Customer IDs:**

- 7971683695 (Go Peru Now)
- 1764627591

**Currency:** PEN (Peruvian Sol)  
**Timezone:** America/Lima

Use either customer ID when running examples or scripts.

---

## Available Services

### 1. CustomerService

- `list_accessible_customers()` - Get all accounts
- `get_customer_info(customer_id)` - Get account details
- `get_account_hierarchy(customer_id)` - Get sub-accounts

### 2. CampaignService

- `list_campaigns(customer_id, status_filter)` - List campaigns
- `get_campaign_by_id(customer_id, campaign_id)` - Get details
- `create_campaign(...)` - Create new campaign
- `update_campaign_status(...)` - Pause/enable campaigns

### 3. ReportService

- `get_campaign_performance(...)` - Campaign metrics
- `get_keyword_performance(...)` - Keyword analysis
- `get_geographic_performance(...)` - Geographic data
- `get_search_terms_report(...)` - Search queries
- `get_last_7_days()` - Helper for date range
- `get_last_30_days()` - Helper for date range

---

## Common Use Cases

### Daily Reporting Script

```python
from config import GoogleAdsConfig
from services import ReportService
from datetime import datetime

config = GoogleAdsConfig()
client = config.get_client()
report_service = ReportService(client)

# Get yesterday's performance
today = datetime.now().strftime("%Y-%m-%d")
yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

performance = report_service.get_campaign_performance(
    "7971683695",
    yesterday,
    yesterday
)

for perf in performance:
    print(f"Campaign: {perf['campaign_name']}")
    print(f"Cost: ${perf['cost']:.2f}")
    print(f"Conversions: {perf['conversions']}")
    print()
```

### Budget Monitor

```python
from config import GoogleAdsConfig
from services import CampaignService

config = GoogleAdsConfig()
client = config.get_client()
campaign_service = CampaignService(client)

campaigns = campaign_service.list_campaigns("7971683695")

for campaign in campaigns:
    if campaign['cost'] > 100:  # If spent more than $100
        print(f"⚠️  {campaign['name']} spent ${campaign['cost']:.2f}")
```

### Auto-Pause Low Performers

```python
from config import GoogleAdsConfig
from services import CampaignService, ReportService

config = GoogleAdsConfig()
client = config.get_client()
campaign_service = CampaignService(client)
report_service = ReportService(client)

# Get last 7 days
start_date, end_date = report_service.get_last_7_days()
performance = report_service.get_campaign_performance(
    "7971683695",
    start_date,
    end_date
)

for perf in performance:
    # If CTR < 1% and spent > $50, pause it
    if perf['ctr'] < 1.0 and perf['cost'] > 50:
        print(f"Pausing low performer: {perf['campaign_name']}")
        campaign_service.update_campaign_status(
            "7971683695",
            str(perf['campaign_id']),
            "PAUSED"
        )
```

---

## Next Steps

1. **Explore with examples**: `uv run python examples.py`
2. **Create your own scripts** using the examples above
3. **Schedule automated tasks** (reporting, monitoring, etc.)
4. **Build a dashboard** using the API data
5. **Integrate with other tools** (databases, spreadsheets, etc.)

---

## 📖 Full Documentation

- **README.md** - Complete project documentation
- **services/** - Check each service file for all available methods
- **Google Ads API Docs** - https://developers.google.com/google-ads/api

---

**🎉 Your Google Ads API is fully set up and ready to use!**

Run `uv run python examples.py` to get started!
