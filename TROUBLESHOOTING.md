# Troubleshooting: OAuth redirect_uri_mismatch Error

## Error Message

```
Error 400: redirect_uri_mismatch
Acceso bloqueado: La solicitud de esta app no es válida
```

## What This Means

The redirect URI in your OAuth request doesn't match the URIs configured in your Google Cloud Console OAuth credentials.

## ✅ SOLUTION (5 Minutes)

### Step 1: Open Google Cloud Console

Go to: https://console.cloud.google.com/apis/credentials

### Step 2: Find Your OAuth Client

- You should see your OAuth 2.0 Client IDs listed
- Click on the name of your OAuth 2.0 Client ID (the one you downloaded as JSON)

### Step 3: Add Redirect URIs

Scroll down to **"Authorized redirect URIs"** section and add ALL of these:

```
http://localhost:8080/
http://localhost/
http://localhost:8080
http://localhost
urn:ietf:wg:oauth:2.0:oob
```

**How to add them:**

1. Click "+ ADD URI" button
2. Paste one URI
3. Press Enter
4. Repeat for each URI above

### Step 4: Save Changes

- Click the **"SAVE"** button at the bottom
- **IMPORTANT:** Wait 5 minutes for changes to propagate through Google's systems

### Step 5: Download Updated Credentials (Optional but Recommended)

- After saving, download the JSON file again
- Replace your old `client_secret_*.json` file with the new one

### Step 6: Run OAuth Setup Again

```bash
uv run python setup_oauth.py
```

## Why This Happens

When you run `setup_oauth.py`, the OAuth library tries to:

1. Start a local web server (usually on port 8080 or a random port)
2. Open your browser to Google's authorization page
3. After you approve, Google redirects back to: `http://localhost:PORT/`
4. **If this URI isn't registered, Google blocks the request**

## Visual Guide

### Before (Causes Error):

```
Google Cloud Console OAuth Client:
├── Client ID: xxx.apps.googleusercontent.com
├── Client Secret: xxx
└── Authorized redirect URIs: (empty or wrong)
```

### After (Works Correctly):

```
Google Cloud Console OAuth Client:
├── Client ID: xxx.apps.googleusercontent.com
├── Client Secret: xxx
└── Authorized redirect URIs:
    ├── http://localhost:8080/
    ├── http://localhost/
    ├── http://localhost:8080
    ├── http://localhost
    └── urn:ietf:wg:oauth:2.0:oob
```

## Still Having Issues?

### Check 1: Correct Project

Make sure you're editing the OAuth client in the same project where you enabled the Google Ads API.

### Check 2: OAuth Client Type

- Should be **"Desktop app"** or **"Other"**
- NOT "Web application"

### Check 3: API Enabled

Make sure Google Ads API is enabled:
https://console.cloud.google.com/apis/library/googleads.googleapis.com

### Check 4: Wait Time

After saving redirect URIs, changes can take 5-10 minutes to propagate.

## Alternative Method: Use Manual Code Entry

If redirect URIs still don't work, you can use the manual code entry method:

### 1. Update setup_oauth.py

Instead of `run_local_server()`, use `run_console()`:

```python
# In utils/oauth_helper.py, change this line:
creds = flow.run_local_server(port=0)

# To this:
creds = flow.run_console()
```

### 2. Run Setup

```bash
uv run python setup_oauth.py
```

### 3. Follow Instructions

- A URL will be printed
- Copy and paste it in your browser
- Authorize the app
- Copy the authorization code
- Paste it back in the terminal

## Your Credentials Reference

Based on your information:

- **Developer Token**: CiTvVMCB-EynKYWvWPYz6A
- **Company**: Go Peru Now E.I.R.L.
- **Admin**: 176-462-7591

Make sure these are correctly added to `google-ads.yaml`:

```yaml
developer_token: CiTvVMCB-EynKYWvWPYz6A
client_id: YOUR_CLIENT_ID_FROM_JSON
client_secret: YOUR_CLIENT_SECRET_FROM_JSON
refresh_token: WILL_BE_GENERATED_FROM_SETUP
use_proto_plus: True
```

## Quick Commands

```bash
# Run OAuth setup with UV
uv run python setup_oauth.py

# After successful setup, test the connection
uv run python main.py
```

## Need More Help?

1. Check your `client_secret_*.json` file is in the project directory
2. Verify the JSON file contains `client_id` and `client_secret`
3. Make sure you're the owner/admin of the Google Cloud project
4. Ensure you're using the correct Google account (jaujapatino150@gmail.com)

---

**✅ After following these steps, run:** `uv run python setup_oauth.py`
