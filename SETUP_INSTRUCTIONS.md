# 🚨 IMPORTANT: Your OAuth Client Issue + Complete Fix

## ⚠️ Problem Identified

Your `client_secret_*.json` file shows:

```json
{"web": {...}}
```

**This is the WRONG type!** You need **"Desktop app"**, not "Web application".

---

## ✅ COMPLETE FIX (10 Minutes)

### Option 1: Create New Desktop App Credentials (RECOMMENDED)

#### Step 1: Go to Credentials Page

👉 https://console.cloud.google.com/apis/credentials?project=go-peru-now-ads

#### Step 2: Create Desktop App Credentials

1. Click **"+ CREATE CREDENTIALS"**
2. Select **"OAuth client ID"**
3. Application type: **"Desktop app"**
4. Name: "Google Ads Desktop Client" (or any name)
5. Click **"CREATE"**

#### Step 3: Configure Redirect URIs

1. Click on the newly created Desktop app credential
2. Scroll to **"Authorized redirect URIs"**
3. Add these URIs:
   - `http://localhost:8080/`
   - `http://localhost/`
   - `urn:ietf:wg:oauth:2.0:oob`
4. Click **"SAVE"**
5. ⏰ **Wait 5 minutes**

#### Step 4: Download New JSON

1. Click the download icon (⬇️) next to your Desktop app credential
2. Save it to your project folder
3. The new file will be named something like:
   `client_secret_413570971238-xxxxx.apps.googleusercontent.com.json`

#### Step 5: Run OAuth Setup

```bash
uv run python setup_oauth.py
```

---

### Option 2: Modify Existing Web Credentials (Alternative)

If you want to keep using web credentials (not recommended for desktop apps):

#### Step 1: Add Redirect URIs

👉 https://console.cloud.google.com/apis/credentials?project=go-peru-now-ads

1. Click on your existing OAuth client
2. Under **"Authorized redirect URIs"**, add:
   - `http://localhost:8080/`
   - `http://localhost/`
   - `http://localhost:8080`
   - `http://localhost`
3. Click **"SAVE"**
4. ⏰ **Wait 5 minutes**

#### Step 2: Run OAuth Setup

```bash
uv run python setup_oauth.py
```

---

## 📝 Your Credentials Template

Example format:

```yaml
Project: your-project-name
Client ID: YOUR_CLIENT_ID.apps.googleusercontent.com
Client Secret: YOUR_CLIENT_SECRET
Developer Token: YOUR_DEVELOPER_TOKEN
```

---

## 🎯 After Getting Credentials

### Your `google-ads.yaml` Should Look Like This:

```yaml
developer_token: YOUR_DEVELOPER_TOKEN
client_id: YOUR_CLIENT_ID.apps.googleusercontent.com
client_secret: YOUR_CLIENT_SECRET
refresh_token: YOUR_REFRESH_TOKEN_FROM_SETUP_OAUTH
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

### Get Refresh Token:

```bash
uv run python setup_oauth.py
```

The script will output your refresh token - copy it and paste it into the `refresh_token` field above.

---

## 🧪 Test Your Setup

After configuring `google-ads.yaml`:

```bash
uv run python main.py
```

You should see:

```
✓ Successfully authenticated with Google Ads API
Listing Accessible Customer Accounts...
```

---

## 📚 Why Desktop App vs Web App?

| Type                | Use Case                       | Redirect URIs       |
| ------------------- | ------------------------------ | ------------------- |
| **Web Application** | Web servers with fixed URLs    | Needs public domain |
| **Desktop App**     | Scripts, CLI tools, local apps | Uses localhost      |

For this Python project running locally, you need **Desktop App**.

---

## ✅ Complete Checklist

- [ ] Option 1: Create new Desktop app credentials OR Option 2: Add redirect URIs to web app
- [ ] Download credentials JSON (if creating new)
- [ ] Wait 5 minutes after making changes
- [ ] Run: `uv run python setup_oauth.py`
- [ ] Copy refresh token from output
- [ ] Update `google-ads.yaml` with all credentials
- [ ] Test: `uv run python main.py`

---

## 🆘 Need Help?

Common issues:

1. **"redirect_uri_mismatch"** → Redirect URIs not configured or need to wait longer
2. **"invalid_client"** → Wrong client_id or client_secret
3. **"unauthorized_client"** → API not enabled or wrong OAuth scope

Full troubleshooting: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

**Account**: jaujapatino150@gmail.com  
**Company**: Go Peru Now E.I.R.L.  
**Admin**: 176-462-7591
