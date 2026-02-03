"""OAuth2 authentication helper for Google Ads API."""

import json
from pathlib import Path
from typing import Optional

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow


class OAuthHelper:
    """Helper class for Google Ads OAuth2 authentication."""

    SCOPES = ["https://www.googleapis.com/auth/adwords"]

    def __init__(
        self,
        client_secrets_path: str,
        token_path: Optional[str] = None
    ):
        """
        Initialize OAuth Helper.
        
        Args:
            client_secrets_path: Path to client secrets JSON file.
            token_path: Optional path to save/load token file.
        """
        self.client_secrets_path = client_secrets_path
        self.token_path = token_path or "token.json"

    def authenticate(self) -> Credentials:
        """
        Perform OAuth2 authentication flow.
        
        Returns:
            Credentials object with access and refresh tokens.
        """
        creds = None
        
        # Check if token file exists
        if Path(self.token_path).exists():
            creds = Credentials.from_authorized_user_file(
                self.token_path,
                self.SCOPES
            )
        
        # If no valid credentials, let user log in
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("Refreshing access token...")
                creds.refresh(Request())
            else:
                print("Starting OAuth2 flow...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.client_secrets_path,
                    self.SCOPES
                )
                
                # Try local server first, fall back to console if it fails
                try:
                    print("Opening browser for authentication...")
                    print("If this fails with redirect_uri_mismatch, see TROUBLESHOOTING.md\n")
                    creds = flow.run_local_server(port=8080)
                except Exception as e:
                    print(f"\n⚠️  Local server method failed: {e}")
                    print("\nTrying alternative method (manual code entry)...\n")
                    creds = flow.run_console()
            
            # Save credentials for future runs
            with open(self.token_path, "w") as token:
                token.write(creds.to_json())
            
            print(f"Credentials saved to {self.token_path}")
        
        return creds

    def get_refresh_token(self) -> str:
        """
        Get refresh token for google-ads.yaml configuration.
        
        Returns:
            Refresh token string.
        """
        creds = self.authenticate()
        
        if not creds.refresh_token:
            # If no refresh token in current creds, load from file
            with open(self.token_path, "r") as token_file:
                token_data = json.load(token_file)
                return token_data.get("refresh_token", "")
        
        return creds.refresh_token

    def display_setup_instructions(self) -> None:
        """Display instructions for setting up OAuth2 credentials."""
        print("\n" + "="*70)
        print("Google Ads API OAuth2 Setup Instructions")
        print("="*70)
        print("\n1. Go to Google Cloud Console:")
        print("   https://console.cloud.google.com/")
        print("\n2. Create a new project or select existing one")
        print("\n3. Enable Google Ads API:")
        print("   https://console.cloud.google.com/apis/library/googleads.googleapis.com")
        print("\n4. Create OAuth2 credentials:")
        print("   - Go to 'Credentials' page")
        print("   - Click 'Create Credentials' > 'OAuth client ID'")
        print("   - Choose 'Desktop app' as application type")
        print("   - Add these Authorized redirect URIs:")
        print("     • http://localhost:8080/")
        print("     • http://localhost/")
        print("     • urn:ietf:wg:oauth:2.0:oob")
        print("   - Download the JSON file")
        print("\n5. Save the JSON file in this directory")
        print("\n6. Run: uv run python setup_oauth.py")
        print("="*70 + "\n")
