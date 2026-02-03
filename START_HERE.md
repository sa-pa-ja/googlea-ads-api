# 🎯 EXECUTE ESTOS PASOS (Español/English)

## 🇪🇸 SOLUCIÓN EN ESPAÑOL

### Problema

Error 400: redirect_uri_mismatch - La app no puede autenticar porque las URIs no están configuradas.

### ✅ Solución Rápida (5 minutos)

#### Paso 1: Abrir Google Cloud Console

🔗 **Clic aquí**: https://console.cloud.google.com/apis/credentials?project=go-peru-now-ads

#### Paso 2: Crear credenciales de "Desktop app"

1. Clic en **"+ CREAR CREDENCIALES"**
2. Seleccionar **"ID de cliente de OAuth"**
3. Tipo de aplicación: **"Aplicación de escritorio"** (Desktop app)
4. Nombre: "Google Ads Desktop Client"
5. Clic en **"CREAR"**

#### Paso 3: Configurar URIs de redirección

1. Clic en el cliente que acabas de crear
2. Bajar a **"URIs de redireccionamiento autorizados"**
3. Clic en **"+ AGREGAR URI"** y agregar estos URIs (uno por uno):

```
http://localhost:8080/
http://localhost/
urn:ietf:wg:oauth:2.0:oob
```

4. Clic en **"GUARDAR"**
5. ⏰ **Esperar 5 minutos** (importante!)

#### Paso 4: Descargar el nuevo archivo JSON

1. Clic en el ícono de descarga (⬇️) al lado de tu cliente Desktop
2. Guardar el archivo en la carpeta del proyecto
3. Reemplazar el archivo `client_secret_*.json` existente

#### Paso 5: Ejecutar setup OAuth

```bash
uv run python setup_oauth.py
```

Sigue las instrucciones, autoriza la app en el navegador, y copia el refresh_token que aparece.

#### Paso 6: Configurar el archivo `google-ads.yaml`:

```yaml
developer_token: YOUR_DEVELOPER_TOKEN
client_id: YOUR_CLIENT_ID.apps.googleusercontent.com
client_secret: YOUR_CLIENT_SECRET
refresh_token: PEGAR_AQUI_EL_REFRESH_TOKEN
```

Solo necesitas pegar el `refresh_token` del paso 5.

#### Paso 7: Probar

```bash
uv run python main.py
```

---

## 🇺🇸 SOLUTION IN ENGLISH

### Problem

Error 400: redirect_uri_mismatch - The app cannot authenticate because URIs are not configured.

### ✅ Quick Solution (5 minutes)

#### Step 1: Open Google Cloud Console

🔗 **Click here**: https://console.cloud.google.com/apis/credentials?project=go-peru-now-ads

#### Step 2: Create "Desktop app" credentials

1. Click **"+ CREATE CREDENTIALS"**
2. Select **"OAuth client ID"**
3. Application type: **"Desktop app"**
4. Name: "Google Ads Desktop Client"
5. Click **"CREATE"**

#### Step 3: Configure redirect URIs

1. Click on the client you just created
2. Scroll down to **"Authorized redirect URIs"**
3. Click **"+ ADD URI"** and add these URIs (one by one):

```
http://localhost:8080/
http://localhost/
urn:ietf:wg:oauth:2.0:oob
```

4. Click **"SAVE"**
5. ⏰ **Wait 5 minutes** (important!)

#### Step 4: Download the new JSON file

1. Click the download icon (⬇️) next to your Desktop client
2. Save the file in the project folder
3. Replace the existing `client_secret_*.json` file

#### Step 5: Run OAuth setup

```bash
uv run python setup_oauth.py
```

Follow the instructions, authorize the app in the browser, and copy the refresh_token that appears.

#### Step 6: Configure the `google-ads.yaml` file:

```yaml
developer_token: YOUR_DEVELOPER_TOKEN
client_id: YOUR_CLIENT_ID.apps.googleusercontent.com
client_secret: YOUR_CLIENT_SECRET
refresh_token: PASTE_HERE_THE_REFRESH_TOKEN
```

You only need to paste the `refresh_token` from step 5.

#### Step 7: Test

```bash
uv run python main.py
```

---

## 📋 Checklist

- [ ] Crear credenciales "Desktop app" / Create "Desktop app" credentials
- [ ] Agregar URIs de redirección / Add redirect URIs
- [ ] Esperar 5 minutos / Wait 5 minutes
- [ ] Descargar JSON / Download JSON
- [ ] Ejecutar: `uv run python setup_oauth.py`
- [ ] Copiar refresh_token a google-ads.yaml
- [ ] Probar: `uv run python main.py`

---

## 🆘 ¿Problemas? / Issues?

**Español**: Ver [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) para ayuda completa  
**English**: See [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) for complete help

**Cuenta / Account**: jaujapatino150@gmail.com  
**Empresa / Company**: Go Peru Now E.I.R.L.
