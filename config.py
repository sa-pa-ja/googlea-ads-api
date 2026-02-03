"""Configuration module for Google Ads API."""

import os
from pathlib import Path
from typing import Optional

from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException


class GoogleAdsConfig:
    """Manages Google Ads API configuration and client initialization."""

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize Google Ads configuration.
        
        Args:
            config_path: Path to google-ads.yaml file. If None, uses default location.
        """
        if config_path is None:
            config_path = Path(__file__).parent / "google-ads.yaml"
        
        self.config_path = str(config_path)
        self._client = None

    def get_client(self) -> GoogleAdsClient:
        """
        Get or create a Google Ads API client.
        
        Returns:
            GoogleAdsClient: Configured Google Ads API client.
            
        Raises:
            FileNotFoundError: If configuration file doesn't exist.
            ValueError: If configuration is invalid.
        """
        if self._client is None:
            if not os.path.exists(self.config_path):
                raise FileNotFoundError(
                    f"Configuration file not found: {self.config_path}\n"
                    "Please create google-ads.yaml with your credentials."
                )
            
            try:
                self._client = GoogleAdsClient.load_from_storage(self.config_path)
            except Exception as e:
                raise ValueError(f"Failed to load Google Ads client: {str(e)}")
        
        return self._client

    @staticmethod
    def handle_google_ads_exception(exception: GoogleAdsException) -> None:
        """
        Handle and log Google Ads API exceptions professionally.
        
        Args:
            exception: The GoogleAdsException to handle.
        """
        print(f"\nRequest ID: {exception.request_id}")
        
        for error in exception.failure.errors:
            print(f"\tError Code: {error.error_code}")
            
            if error.location:
                for field_path_element in error.location.field_path_elements:
                    print(f"\t\tField: {field_path_element.field_name}")
            
            print(f"\tError Message: {error.message}")
            
            if error.error_code.request_error:
                print("\t\tRequest Error Type: "
                      f"{error.error_code.request_error.name}")
