"""Campaign management operations for Google Ads API."""

from typing import List, Dict, Any, Optional
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException


class CampaignService:
    """Handles campaign-related operations."""

    def __init__(self, client: GoogleAdsClient):
        """
        Initialize Campaign Service.
        
        Args:
            client: Configured GoogleAdsClient instance.
        """
        self.client = client

    def list_campaigns(
        self,
        customer_id: str,
        status_filter: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        List all campaigns for a customer account.
        
        Args:
            customer_id: The Google Ads customer ID.
            status_filter: Optional status filter (ENABLED, PAUSED, REMOVED).
            
        Returns:
            List of dictionaries containing campaign information.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = """
            SELECT
                campaign.id,
                campaign.name,
                campaign.status,
                campaign.advertising_channel_type,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions,
                metrics.conversions_value
            FROM campaign
        """
        
        if status_filter:
            query += f" WHERE campaign.status = {status_filter}"
        
        query += " ORDER BY campaign.id"
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            campaigns = []
            for batch in response:
                for row in batch.results:
                    campaign = row.campaign
                    metrics = row.metrics
                    
                    campaigns.append({
                        "id": campaign.id,
                        "name": campaign.name,
                        "status": campaign.status.name,
                        "type": campaign.advertising_channel_type.name,
                        "impressions": metrics.impressions,
                        "clicks": metrics.clicks,
                        "cost": metrics.cost_micros / 1_000_000,  # Convert to currency
                        "conversions": metrics.conversions,
                        "conversion_value": metrics.conversions_value,
                    })
            
            return campaigns
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise

    def get_campaign_by_id(
        self,
        customer_id: str,
        campaign_id: str
    ) -> Optional[Dict[str, Any]]:
        """
        Get detailed information about a specific campaign.
        
        Args:
            customer_id: The Google Ads customer ID.
            campaign_id: The campaign ID to retrieve.
            
        Returns:
            Dictionary containing campaign details or None if not found.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = f"""
            SELECT
                campaign.id,
                campaign.name,
                campaign.status,
                campaign.advertising_channel_type,
                campaign.advertising_channel_sub_type,
                campaign.budget,
                campaign.bidding_strategy_type,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions,
                metrics.conversions_value,
                metrics.ctr,
                metrics.average_cpc
            FROM campaign
            WHERE campaign.id = {campaign_id}
        """
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            for batch in response:
                for row in batch.results:
                    campaign = row.campaign
                    metrics = row.metrics
                    
                    return {
                        "id": campaign.id,
                        "name": campaign.name,
                        "status": campaign.status.name,
                        "type": campaign.advertising_channel_type.name,
                        "bidding_strategy": campaign.bidding_strategy_type.name,
                        "impressions": metrics.impressions,
                        "clicks": metrics.clicks,
                        "cost": metrics.cost_micros / 1_000_000,
                        "conversions": metrics.conversions,
                        "conversion_value": metrics.conversions_value,
                        "ctr": metrics.ctr,
                        "avg_cpc": metrics.average_cpc / 1_000_000,
                    }
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise
        
        return None

    def create_campaign(
        self,
        customer_id: str,
        campaign_name: str,
        budget_amount_micros: int,
        channel_type: str = "SEARCH"
    ) -> str:
        """
        Create a new campaign.
        
        Args:
            customer_id: The Google Ads customer ID.
            campaign_name: Name for the new campaign.
            budget_amount_micros: Budget in micros (e.g., 50_000_000 = $50).
            channel_type: Advertising channel type (SEARCH, DISPLAY, etc.).
            
        Returns:
            Resource name of the created campaign.
        """
        campaign_service = self.client.get_service("CampaignService")
        campaign_budget_service = self.client.get_service("CampaignBudgetService")
        
        # Create campaign budget
        budget_operation = self.client.get_type("CampaignBudgetOperation")
        campaign_budget = budget_operation.create
        campaign_budget.name = f"{campaign_name} Budget"
        campaign_budget.amount_micros = budget_amount_micros
        campaign_budget.delivery_method = self.client.enums.BudgetDeliveryMethodEnum.STANDARD
        
        try:
            budget_response = campaign_budget_service.mutate_campaign_budgets(
                customer_id=customer_id,
                operations=[budget_operation]
            )
            budget_resource_name = budget_response.results[0].resource_name
            
            # Create campaign
            campaign_operation = self.client.get_type("CampaignOperation")
            campaign = campaign_operation.create
            campaign.name = campaign_name
            campaign.advertising_channel_type = getattr(
                self.client.enums.AdvertisingChannelTypeEnum,
                channel_type
            )
            campaign.status = self.client.enums.CampaignStatusEnum.PAUSED
            campaign.manual_cpc.enhanced_cpc_enabled = True
            campaign.campaign_budget = budget_resource_name
            campaign.network_settings.target_google_search = True
            campaign.network_settings.target_search_network = True
            campaign.network_settings.target_content_network = False
            campaign.network_settings.target_partner_search_network = False
            
            campaign_response = campaign_service.mutate_campaigns(
                customer_id=customer_id,
                operations=[campaign_operation]
            )
            
            campaign_resource_name = campaign_response.results[0].resource_name
            print(f"Created campaign: {campaign_resource_name}")
            
            return campaign_resource_name
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise

    def update_campaign_status(
        self,
        customer_id: str,
        campaign_id: str,
        status: str
    ) -> None:
        """
        Update campaign status.
        
        Args:
            customer_id: The Google Ads customer ID.
            campaign_id: The campaign ID to update.
            status: New status (ENABLED, PAUSED, REMOVED).
        """
        campaign_service = self.client.get_service("CampaignService")
        
        campaign_operation = self.client.get_type("CampaignOperation")
        campaign = campaign_operation.update
        
        campaign.resource_name = campaign_service.campaign_path(
            customer_id, campaign_id
        )
        campaign.status = getattr(self.client.enums.CampaignStatusEnum, status)
        
        campaign_operation.update_mask = self.client.get_type("FieldMask")
        campaign_operation.update_mask.paths.append("status")
        
        try:
            response = campaign_service.mutate_campaigns(
                customer_id=customer_id,
                operations=[campaign_operation]
            )
            print(f"Updated campaign: {response.results[0].resource_name}")
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise
