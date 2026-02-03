# 🔧 QUICK FIX: redirect_uri_mismatch Error

## ⚡ 3-Minute Fix

### 1️⃣ Open Google Cloud Console

👉 **Click here**: https://console.cloud.google.com/apis/credentials

### 2️⃣ Find Your OAuth Client

Look for: **"OAuth 2.0 Client IDs"** section

- You'll see your client (probably named something like "Desktop client" or your app name)
- **Click on it**

### 3️⃣ Add Redirect URIs

Scroll to **"Authorized redirect URIs"**

Click **"+ ADD URI"** and add these **ONE BY ONE**:

```
http://localhost:8080/
```

Click **"+ ADD URI"** again and add:

```
http://localhost/
```

Click **"+ ADD URI"** again and add:

```
urn:ietf:wg:oauth:2.0:oob
```

### 4️⃣ Save

- Click the blue **"SAVE"** button at the bottom
- ⏰ **Wait 5 minutes** (important!)

### 5️⃣ Try Again

```bash
uv run python setup_oauth.py
```

---

## 📸 Visual Reference

### What You Should See in Google Cloud Console:

```
┌─────────────────────────────────────────────────────┐
│ OAuth 2.0 Client ID                                 │
├─────────────────────────────────────────────────────┤
│ Client ID:                                          │
│ 413570971238-xxx.apps.googleusercontent.com         │
│                                                     │
│ Client Secret:                                      │
│ xxxxxxxxxxxxxxxxxx                                  │
│                                                     │
│ Authorized redirect URIs:                           │
│ ┌───────────────────────────────────────┐          │
│ │ http://localhost:8080/                │ [×]      │
│ ├───────────────────────────────────────┤          │
│ │ http://localhost/                     │ [×]      │
│ ├───────────────────────────────────────┤          │
│ │ urn:ietf:wg:oauth:2.0:oob             │ [×]      │
│ └───────────────────────────────────────┘          │
│                                          [+ ADD URI] │
│                                                     │
│                                 [CANCEL]  [SAVE]    │
└─────────────────────────────────────────────────────┘
```

---

## 🚀 After Fixing

Once you complete OAuth setup, add these to your `google-ads.yaml`:

```yaml
developer_token: CiTvVMCB-EynKYWvWPYz6A
client_id: 413570971238-lji7t82623md5qmrq8p2ue56sd2e4h27.apps.googleusercontent.com
client_secret: YOUR_CLIENT_SECRET_FROM_JSON_FILE
refresh_token: YOUR_REFRESH_TOKEN_FROM_SETUP_OAUTH
use_proto_plus: True
```

### Get Your Client Secret:

Open your `client_secret_413570971238-lji7t82623md5qmrq8p2ue56sd2e4h27.apps.googleusercontent.com.json` file and find the `client_secret` value.

---

## ✅ Complete Setup Checklist

- [ ] Add redirect URIs to Google Cloud Console
- [ ] Wait 5 minutes
- [ ] Run: `uv run python setup_oauth.py`
- [ ] Copy refresh token from output
- [ ] Add all credentials to `google-ads.yaml`
- [ ] Test: `uv run python main.py`

---

## 🆘 Still Not Working?

See the full [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guide.

Or try the manual method:

1. Open [utils/oauth_helper.py](utils/oauth_helper.py)
2. The script will automatically try the manual method if the first one fails
3. You'll get a URL to paste in your browser
4. Copy the code back to the terminal
