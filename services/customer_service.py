"""Customer-related operations for Google Ads API."""

from typing import List, Dict, Any
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException


class CustomerService:
    """Handles customer account operations."""

    def __init__(self, client: GoogleAdsClient):
        """
        Initialize Customer Service.
        
        Args:
            client: Configured GoogleAdsClient instance.
        """
        self.client = client

    def list_accessible_customers(self) -> List[str]:
        """
        List all customer IDs accessible to the authenticated user.
        
        Returns:
            List of customer IDs (as strings).
            
        Raises:
            GoogleAdsException: If API request fails.
        """
        customer_service = self.client.get_service("CustomerService")
        
        try:
            accessible_customers = customer_service.list_accessible_customers()
            return accessible_customers.resource_names
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise

    def get_customer_info(self, customer_id: str) -> Dict[str, Any]:
        """
        Get detailed information about a customer.
        
        Args:
            customer_id: The Google Ads customer ID.
            
        Returns:
            Dictionary containing customer information.
            
        Raises:
            GoogleAdsException: If API request fails.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = """
            SELECT
                customer.id,
                customer.descriptive_name,
                customer.currency_code,
                customer.time_zone,
                customer.tracking_url_template,
                customer.auto_tagging_enabled,
                customer.status
            FROM customer
            WHERE customer.id = {customer_id}
        """.format(customer_id=customer_id)
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            for batch in response:
                for row in batch.results:
                    customer = row.customer
                    return {
                        "id": customer.id,
                        "name": customer.descriptive_name,
                        "currency": customer.currency_code,
                        "timezone": customer.time_zone,
                        "auto_tagging": customer.auto_tagging_enabled,
                        "status": customer.status.name,
                    }
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise
        
        return {}

    def get_account_hierarchy(self, customer_id: str) -> List[Dict[str, Any]]:
        """
        Get the account hierarchy for a manager account.
        
        Args:
            customer_id: The manager customer ID.
            
        Returns:
            List of dictionaries containing account hierarchy information.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = """
            SELECT
                customer_client.client_customer,
                customer_client.level,
                customer_client.manager,
                customer_client.descriptive_name,
                customer_client.currency_code,
                customer_client.time_zone,
                customer_client.id
            FROM customer_client
            WHERE customer_client.level <= 1
        """
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            accounts = []
            for batch in response:
                for row in batch.results:
                    client = row.customer_client
                    accounts.append({
                        "id": client.id,
                        "name": client.descriptive_name,
                        "is_manager": client.manager,
                        "level": client.level,
                        "currency": client.currency_code,
                        "timezone": client.time_zone,
                    })
            
            return accounts
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise
