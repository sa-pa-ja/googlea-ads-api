# Google Ads API - Professional Python Integration

A professional, production-ready implementation of the Google Ads API in Python with best practices, comprehensive error handling, and modular architecture. Built with **UV** for fast, reliable dependency management.

## 🚀 Features

- **Modular Architecture**: Organized services for campaigns, customers, and reporting
- **OAuth2 Authentication**: Secure authentication flow with token management
- **Comprehensive Error Handling**: Professional exception handling and logging
- **Type Hints**: Full type annotations for better code quality
- **Best Practices**: Following Google Ads API best practices and conventions
- **Ready-to-Use Services**:
  - Customer account management
  - Campaign CRUD operations
  - Performance reporting and analytics
  - Keyword analysis
  - Geographic performance
  - Search terms reporting

## 📋 Prerequisites

1. **UV Package Manager**: Install UV from [astral.sh/uv](https://astral.sh/uv)
2. **Python 3.13+**: Managed automatically by UV
3. **Google Ads Account**: Active Google Ads account with API access
4. **Developer Token**: Apply for a developer token at [Google Ads API Center](https://ads.google.com/home/tools/api-center/)
5. **Google Cloud Project**: Set up OAuth2 credentials

## 🛠️ Installation

1. **Install dependencies using UV**:

```bash
uv sync
```

2. **Verify installation**:

```bash
uv run python --version
```

3. **Configure OAuth2 credentials**:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing
   - Enable Google Ads API
   - Create OAuth2 credentials (Desktop app)
   - Download the JSON file and save it in the project root

4. **Run OAuth setup with UV**:

```bash
uv run python setup_oauth.py
```

5. **Configure google-ads.yaml**:

```yaml
developer_token: YOUR_DEVELOPER_TOKEN
client_id: YOUR_CLIENT_ID
client_secret: YOUR_CLIENT_SECRET
refresh_token: YOUR_REFRESH_TOKEN # Generated from setup_oauth.py
use_proto_plus: True
```

## 📚 Project Structure

```
google-ads-api-gpn/
├── config.py                 # Configuration and client initialization
├── main.py                   # Main application entry point
├── setup_oauth.py           # OAuth2 setup script
├── google-ads.yaml          # API credentials (DO NOT COMMIT)
├── services/
│   ├── __init__.py
│   ├── campaign_service.py  # Campaign management
│   ├── customer_service.py  # Customer operations
│   └── report_service.py    # Reporting and analytics
├── utils/
│   ├── __init__.py
│   ├── oauth_helper.py      # OAuth2 authentication
│   └── validators.py        # Input validation utilities
└── README.md
```

## 💻 Usage Examples

### Basic Setup

```python
from config import GoogleAdsConfig
from services import CampaignService, CustomerService, ReportService

# Initialize client
config = GoogleAdsConfig()
client = config.get_client()

# Initialize services
customer_service = CustomerService(client)
campaign_service = CampaignService(client)
report_service = ReportService(client)
```

### List Customer Accounts

```python
# Get all accessible customer accounts
customers = customer_service.list_accessible_customers()
for customer in customers:
    customer_id = customer.split("/")[-1]
    print(f"Customer ID: {customer_id}")
```

### Get Customer Information

```python
# Get detailed customer information
customer_info = customer_service.get_customer_info("1234567890")
print(f"Name: {customer_info['name']}")
print(f"Currency: {customer_info['currency']}")
print(f"Timezone: {customer_info['timezone']}")
```

### List Campaigns

```python
# List all enabled campaigns
campaigns = campaign_service.list_campaigns(
    customer_id="1234567890",
    status_filter="ENABLED"
)

for campaign in campaigns:
    print(f"Campaign: {campaign['name']}")
    print(f"  Impressions: {campaign['impressions']:,}")
    print(f"  Clicks: {campaign['clicks']:,}")
    print(f"  Cost: ${campaign['cost']:,.2f}")
```

### Create a Campaign

```python
# Create a new search campaign
campaign_resource = campaign_service.create_campaign(
    customer_id="1234567890",
    campaign_name="My New Campaign",
    budget_amount_micros=50_000_000,  # $50
    channel_type="SEARCH"
)
print(f"Created: {campaign_resource}")
```

### Update Campaign Status

```python
# Pause a campaign
campaign_service.update_campaign_status(
    customer_id="1234567890",
    campaign_id="987654321",
    status="PAUSED"
)
```

### Get Performance Report

```python
# Get campaign performance for last 30 days
start_date, end_date = report_service.get_last_30_days()

performance = report_service.get_campaign_performance(
    customer_id="1234567890",
    start_date=start_date,
    end_date=end_date
)

for perf in performance:
    print(f"{perf['campaign_name']}: {perf['conversions']} conversions")
```

### Get Keyword Performance

```python
# Analyze keyword performance
keywords = report_service.get_keyword_performance(
    customer_id="1234567890",
    start_date="2026-01-01",
    end_date="2026-01-31",
    campaign_id="987654321"
)

for keyword in keywords:
    print(f"Keyword: {keyword['keyword_text']}")
    print(f"  Quality Score: {keyword['quality_score']}")
    print(f"  CTR: {keyword['ctr']}%")
```

### Get Search Terms Report

```python
# View actual search queries
search_terms = report_service.get_search_terms_report(
    customer_id="1234567890",
    start_date="2026-01-15",
    end_date="2026-02-01"
)

for term in search_terms:
    print(f"Search Term: {term['search_term']}")
    print(f"  Match Type: {term['match_type']}")
    print(f"  Clicks: {term['clicks']}")
```

## 🔒 Security Best Practices

1. **Never commit credentials**: Add `google-ads.yaml` and `.env` to `.gitignore`
2. **Use environment variables**: Store sensitive data in environment variables
3. **Rotate tokens regularly**: Refresh OAuth tokens periodically
4. **Limit access**: Use least-privilege principle for API access
5. **Monitor usage**: Track API quota usage and set up alerts

## 🎯 API Best Practices

1. **Use streaming for large datasets**: Leverage `search_stream` for better performance
2. **Batch operations**: Group multiple mutations in single requests
3. **Cache client instances**: Reuse GoogleAdsClient instances
4. **Handle rate limits**: Implement exponential backoff for retries
5. **Use specific fields**: Only request fields you need in queries
6. **Monitor API quotas**: Track your API usage to avoid limits

## 📊 Error Handling

The implementation includes comprehensive error handling:

```python
from google.ads.googleads.errors import GoogleAdsException
from config import GoogleAdsConfig

try:
    campaigns = campaign_service.list_campaigns(customer_id)
except GoogleAdsException as ex:
    GoogleAdsConfig.handle_google_ads_exception(ex)
except Exception as e:
    print(f"Unexpected error: {e}")
```

## 🧪 Testing

Run the main script with UV to test your integration:

```bash
uv run python main.py
```

This will:

- Authenticate with Google Ads API
- List accessible customer accounts
- Display customer information
- List active campaigns
- Show performance metrics for last 7 days

## 📖 Documentation

- [UV Documentation](https://docs.astral.sh/uv/) - Fast Python package manager
- [Google Ads API Documentation](https://developers.google.com/google-ads/api/docs/start)
- [Google Ads Python Client Library](https://github.com/googleads/google-ads-python)
- [GAQL Query Language Reference](https://developers.google.com/google-ads/api/docs/query/overview)
- [API Best Practices](https://developers.google.com/google-ads/api/docs/best-practices/overview)

## 🚀 UV Quick Reference

```bash
# Install dependencies
uv sync

# Add a new package
uv add package-name

# Remove a package
uv remove package-name

# Run Python scripts
uv run python script.py

# Run with specific Python version
uv run --python 3.13 python script.py

# Update all dependencies
uv lock --upgrade

# Show installed packages
uv pip list
```

## 🤝 Contributing

This is a professional template. Customize it for your specific needs:

1. Add more service methods as needed
2. Implement custom reporting logic
3. Add database integration for data persistence
4. Create scheduled jobs for automated reporting
5. Build a web interface or API wrapper

## 📝 License

This implementation is provided as a professional template for educational and commercial use.

## ⚠️ Important Notes

- **Developer Token**: You need an approved developer token from Google
- **API Limits**: Be aware of rate limits and quotas
- **Test Account**: Use a test account for development
- **Billing**: Some operations may affect campaign billing
- **Version**: This uses Google Ads API v18 (latest stable)

## 🆘 Troubleshooting

### Authentication Errors

- Verify credentials in `google-ads.yaml`
- Ensure OAuth tokens are not expired
- Check developer token is approved

### API Quota Errors

- Monitor your API usage in Google Cloud Console
- Implement rate limiting in production
- Use batch operations when possible

### Query Errors

- Validate GAQL syntax
- Check field availability in API version
- Ensure proper date formats (YYYY-MM-DD)

## 📧 Support

For issues with:

- **This Implementation**: Review the code comments and examples
- **Google Ads API**: Check [official documentation](https://developers.google.com/google-ads/api)
- **OAuth Issues**: Review [Google OAuth documentation](https://developers.google.com/identity/protocols/oauth2)

---

**Built with ❤️ for professional Google Ads API integration**
