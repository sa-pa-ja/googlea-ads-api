# Quick Start Guide - Google Ads API with UV

This guide shows how to quickly get started with the Google Ads API using UV.

## Prerequisites

Install UV if you haven't already:

```bash
# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Setup Steps

### 1. Install Dependencies

```bash
uv sync
```

### 2. Set Up OAuth Credentials

First, get your OAuth credentials from Google Cloud Console:

- Visit https://console.cloud.google.com/
- Create/select a project
- Enable Google Ads API
- Create OAuth2 credentials (Desktop app)
- Download the JSON file to this directory

### 3. Generate Refresh Token

```bash
uv run python setup_oauth.py
```

This will:

- Open a browser for authentication
- Generate a refresh token
- Save it to `token.json`

### 4. Configure google-ads.yaml

Copy the template and add your credentials:

```yaml
developer_token: YOUR_DEVELOPER_TOKEN # From Google Ads API Center
client_id: YOUR_CLIENT_ID # From OAuth credentials
client_secret: YOUR_CLIENT_SECRET # From OAuth credentials
refresh_token: YOUR_REFRESH_TOKEN # From setup_oauth.py output
use_proto_plus: True

logging:
  version: 1
  disable_existing_loggers: False
  formatters:
    default_fmt:
      format: "[%(asctime)s - %(levelname)s] %(message)s"
      datefmt: "%Y-%m-%d %H:%M:%S"
  handlers:
    default_handler:
      class: logging.StreamHandler
      formatter: default_fmt
  loggers:
    google.ads.googleads.client:
      level: INFO
      handlers: [default_handler]
```

### 5. Run the Demo

```bash
uv run python main.py
```

## Common UV Commands

```bash
# Run Python with UV
uv run python script.py

# Add a new dependency
uv add package-name

# Remove a dependency
uv remove package-name

# Update dependencies
uv lock --upgrade

# Show project info
uv pip show google-ads

# List installed packages
uv pip list

# Create a new virtual environment (UV handles this automatically)
uv venv
```

## Example Usage

### Quick Test Script

```python
# test_connection.py
from config import GoogleAdsConfig
from services import CustomerService

def test_connection():
    config = GoogleAdsConfig()
    client = config.get_client()

    customer_service = CustomerService(client)
    customers = customer_service.list_accessible_customers()

    print(f"✓ Connected! Found {len(customers)} customer accounts")
    for customer in customers:
        print(f"  - {customer}")

if __name__ == "__main__":
    test_connection()
```

Run it with:

```bash
uv run python test_connection.py
```

## Troubleshooting

### UV Not Found

```bash
# Check if UV is installed
uv --version

# If not, install it
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Dependency Issues

```bash
# Clear cache and reinstall
uv cache clean
uv sync --refresh
```

### Python Version Issues

```bash
# UV will automatically download Python 3.13+
uv python install 3.13
uv run --python 3.13 python main.py
```

## Next Steps

1. ✅ Get your Developer Token from [Google Ads API Center](https://ads.google.com/home/tools/api-center/)
2. ✅ Complete OAuth setup with `uv run python setup_oauth.py`
3. ✅ Configure your `google-ads.yaml`
4. ✅ Run `uv run python main.py` to verify setup
5. 🚀 Start building your integration!

## Resources

- **UV Docs**: https://docs.astral.sh/uv/
- **Google Ads API**: https://developers.google.com/google-ads/api
- **This Project**: See `README.md` for detailed documentation

---

💡 **Tip**: UV is significantly faster than pip and automatically manages Python versions and virtual environments!
