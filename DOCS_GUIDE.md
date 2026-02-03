# 📚 Documentation Guide

## 🚀 Start Here - Which Document to Read?

### 1️⃣ If you're getting the redirect_uri_mismatch error RIGHT NOW:

👉 **Read**: [START_HERE.md](START_HERE.md) (Available in English & Spanish)

### 2️⃣ If you want quick setup instructions:

👉 **Read**: [FIX_REDIRECT_ERROR.md](FIX_REDIRECT_ERROR.md) (3-minute fix)

### 3️⃣ If you need complete setup guide:

👉 **Read**: [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) (Detailed walkthrough)

### 4️⃣ If you want to understand the whole project:

👉 **Read**: [README.md](README.md) (Full documentation)

### 5️⃣ If you want UV-specific quick start:

👉 **Read**: [QUICKSTART.md](QUICKSTART.md) (UV guide)

### 6️⃣ If you're having OTHER errors:

👉 **Read**: [TROUBLESHOOTING.md](TROUBLESHOOTING.md) (Common issues)

---

## ⚡ Your Situation Summary

**Problem**: Error 400: redirect_uri_mismatch  
**Cause**: OAuth client is "Web" type, needs to be "Desktop app" OR needs redirect URIs configured  
**Solution**: Follow [START_HERE.md](START_HERE.md)

### Your Credentials (Already Configured):

```
✅ Developer Token: CiTvVMCB-EynKYWvWPYz6A
✅ Client ID: 413570971238-lji7t82623md5qmrq8p2ue56sd2e4h27...
✅ Client Secret: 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
❌ Refresh Token: NEED TO GENERATE (run setup_oauth.py)
```

### File Status:

```
✅ google-ads.yaml - Pre-filled with your credentials
✅ setup_oauth.py - Ready to run
✅ All services - Ready to use
❌ OAuth setup - Need to fix redirect URIs first
```

---

## 🎯 Next Steps (In Order):

1. **Fix OAuth redirect URIs** → [START_HERE.md](START_HERE.md)
2. **Run OAuth setup**:
   ```bash
   uv run python setup_oauth.py
   ```
3. **Copy refresh_token** to google-ads.yaml
4. **Test connection**:
   ```bash
   uv run python main.py
   ```

---

## 📞 Your Account Info

- **Email**: jaujapatino150@gmail.com
- **Company**: Go Peru Now E.I.R.L.
- **Admin**: 176-462-7591
- **Project**: go-peru-now-ads

---

## 🆘 Quick Help

**Error 400: redirect_uri_mismatch**  
→ Go to: https://console.cloud.google.com/apis/credentials?project=go-peru-now-ads  
→ Create "Desktop app" credentials  
→ Add redirect URIs: `http://localhost:8080/`, `http://localhost/`, `urn:ietf:wg:oauth:2.0:oob`

**Need Spanish instructions?**  
→ Open [START_HERE.md](START_HERE.md) (tiene instrucciones en español)

---

Made with UV 🚀 for fast Python package management
