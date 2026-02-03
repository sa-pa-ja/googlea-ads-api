"""
OAuth2 Setup Script for Google Ads API
Run this script to generate your refresh token for google-ads.yaml
"""

import sys
from pathlib import Path
from utils.oauth_helper import OAuthHelper


def find_client_secrets_file():
    """Find client secrets JSON file in the project directory."""
    current_dir = Path(__file__).parent
    
    # Look for client_secret_*.json files
    json_files = list(current_dir.glob("client_secret_*.json"))
    
    if not json_files:
        return None
    
    if len(json_files) == 1:
        return str(json_files[0])
    
    # If multiple files, let user choose
    print("\nMultiple client secret files found:")
    for idx, file in enumerate(json_files, 1):
        print(f"{idx}. {file.name}")
    
    while True:
        try:
            choice = int(input("\nSelect file number: "))
            if 1 <= choice <= len(json_files):
                return str(json_files[choice - 1])
        except (ValueError, IndexError):
            pass
        print("Invalid choice. Please try again.")


def main():
    """Main OAuth setup flow."""
    print("\n" + "=" * 70)
    print("Google Ads API - OAuth2 Setup")
    print("=" * 70 + "\n")
    
    # Find client secrets file
    client_secrets_path = find_client_secrets_file()
    
    if not client_secrets_path:
        print("❌ No client_secret_*.json file found!")
        print("\nPlease follow these steps:")
        
        oauth_helper = OAuthHelper("")
        oauth_helper.display_setup_instructions()
        
        print("After downloading the credentials file, place it in this directory")
        print(f"Directory: {Path(__file__).parent}")
        print("\nThen run this script again.")
        sys.exit(1)
    
    print(f"✓ Found credentials file: {Path(client_secrets_path).name}\n")
    
    # Initialize OAuth helper
    oauth_helper = OAuthHelper(client_secrets_path)
    
    try:
        print("Starting OAuth2 authentication flow...")
        print("A browser window will open for you to authorize access.\n")
        
        print("⚠️  IMPORTANT: If you see 'redirect_uri_mismatch' error:")
        print("   1. The redirect URI needs to be added to Google Cloud Console")
        print("   2. Common redirect URIs: http://localhost:8080/, http://localhost/")
        print("   3. See instructions below if authentication fails\n")
        
        # Authenticate and get refresh token
        refresh_token = oauth_helper.get_refresh_token()
        
        print("\n" + "=" * 70)
        print("✓ Authentication Successful!")
        print("=" * 70)
        print("\nYour refresh token has been saved to token.json")
        print("\nTo complete setup, add this refresh token to your google-ads.yaml:")
        print("-" * 70)
        print(f"refresh_token: {refresh_token}")
        print("-" * 70)
        
        print("\nNext steps:")
        print("1. Open google-ads.yaml")
        print("2. Add the refresh token above")
        print("3. Fill in your developer_token, client_id, and client_secret")
        print("4. Run with UV: uv run python main.py")
        
        print("\n✓ Setup complete!")
        
    except Exception as e:
        error_str = str(e).lower()
        print(f"\n❌ Authentication failed: {e}")
        
        if "redirect" in error_str or "uri" in error_str or "400" in error_str:
            print("\n" + "=" * 70)
            print("🔧 REDIRECT URI MISMATCH ERROR - HOW TO FIX")
            print("=" * 70)
            print("\nThis error occurs when the redirect URI is not configured correctly.")
            print("\nSTEP-BY-STEP FIX:")
            print("\n1. Go to Google Cloud Console:")
            print("   https://console.cloud.google.com/apis/credentials")
            
            print("\n2. Click on your OAuth 2.0 Client ID")
            
            print("\n3. Under 'Authorized redirect URIs', add these URIs:")
            print("   • http://localhost:8080/")
            print("   • http://localhost/")
            print("   • http://localhost:8080")
            print("   • http://localhost")
            print("   • urn:ietf:wg:oauth:2.0:oob")
            
            print("\n4. Click 'SAVE'")
            
            print("\n5. Wait 5 minutes for changes to propagate")
            
            print("\n6. Run this script again:")
            print("   uv run python setup_oauth.py")
            
            print("\n" + "=" * 70)
        else:
            print("\nPlease check your client secrets file and try again.")
        
        sys.exit(1)


if __name__ == "__main__":
    main()
