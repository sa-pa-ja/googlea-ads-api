"""Reporting operations for Google Ads API."""

from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException


class ReportService:
    """Handles reporting and analytics operations."""

    def __init__(self, client: GoogleAdsClient):
        """
        Initialize Report Service.
        
        Args:
            client: Configured GoogleAdsClient instance.
        """
        self.client = client

    def get_campaign_performance(
        self,
        customer_id: str,
        start_date: str,
        end_date: str,
        campaign_ids: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """
        Get campaign performance metrics for a date range.
        
        Args:
            customer_id: The Google Ads customer ID.
            start_date: Start date in YYYY-MM-DD format.
            end_date: End date in YYYY-MM-DD format.
            campaign_ids: Optional list of campaign IDs to filter.
            
        Returns:
            List of dictionaries containing performance metrics.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = f"""
            SELECT
                campaign.id,
                campaign.name,
                campaign.status,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions,
                metrics.conversions_value,
                metrics.ctr,
                metrics.average_cpc,
                metrics.average_cpm
            FROM campaign
            WHERE segments.date BETWEEN '{start_date}' AND '{end_date}'
        """
        
        if campaign_ids:
            campaign_filter = ", ".join(campaign_ids)
            query += f" AND campaign.id IN ({campaign_filter})"
        
        query += " ORDER BY metrics.impressions DESC"
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            performance_data = []
            for batch in response:
                for row in batch.results:
                    campaign = row.campaign
                    metrics = row.metrics
                    
                    # Calculate conversion rate manually
                    conversion_rate = 0
                    cost_per_conversion = 0
                    if metrics.clicks > 0:
                        conversion_rate = round((metrics.conversions / metrics.clicks) * 100, 2)
                    if metrics.conversions > 0:
                        cost_per_conversion = (metrics.cost_micros / 1_000_000) / metrics.conversions
                    
                    performance_data.append({
                        "campaign_id": campaign.id,
                        "campaign_name": campaign.name,
                        "status": campaign.status.name,
                        "impressions": metrics.impressions,
                        "clicks": metrics.clicks,
                        "cost": metrics.cost_micros / 1_000_000,
                        "conversions": metrics.conversions,
                        "conversion_value": metrics.conversions_value,
                        "ctr": round(metrics.ctr * 100, 2),  # Convert to percentage
                        "avg_cpc": metrics.average_cpc / 1_000_000,
                        "avg_cpm": metrics.average_cpm / 1_000_000,
                        "conversion_rate": conversion_rate,
                        "cost_per_conversion": round(cost_per_conversion, 2),
                    })
            
            return performance_data
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise

    def get_keyword_performance(
        self,
        customer_id: str,
        start_date: str,
        end_date: str,
        campaign_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Get keyword performance metrics.
        
        Args:
            customer_id: The Google Ads customer ID.
            start_date: Start date in YYYY-MM-DD format.
            end_date: End date in YYYY-MM-DD format.
            campaign_id: Optional campaign ID to filter.
            
        Returns:
            List of dictionaries containing keyword metrics.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = f"""
            SELECT
                campaign.id,
                campaign.name,
                ad_group.id,
                ad_group.name,
                ad_group_criterion.keyword.text,
                ad_group_criterion.keyword.match_type,
                ad_group_criterion.quality_info.quality_score,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions,
                metrics.ctr,
                metrics.average_cpc
            FROM keyword_view
            WHERE segments.date BETWEEN '{start_date}' AND '{end_date}'
              AND ad_group_criterion.status = 'ENABLED'
        """
        
        if campaign_id:
            query += f" AND campaign.id = {campaign_id}"
        
        query += " ORDER BY metrics.clicks DESC LIMIT 100"
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            keywords = []
            for batch in response:
                for row in batch.results:
                    campaign = row.campaign
                    ad_group = row.ad_group
                    keyword = row.ad_group_criterion.keyword
                    quality = row.ad_group_criterion.quality_info
                    metrics = row.metrics
                    
                    keywords.append({
                        "campaign_id": campaign.id,
                        "campaign_name": campaign.name,
                        "ad_group_id": ad_group.id,
                        "ad_group_name": ad_group.name,
                        "keyword_text": keyword.text,
                        "match_type": keyword.match_type.name,
                        "quality_score": quality.quality_score,
                        "impressions": metrics.impressions,
                        "clicks": metrics.clicks,
                        "cost": metrics.cost_micros / 1_000_000,
                        "conversions": metrics.conversions,
                        "ctr": round(metrics.ctr * 100, 2),
                        "avg_cpc": metrics.average_cpc / 1_000_000,
                    })
            
            return keywords
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise

    def get_geographic_performance(
        self,
        customer_id: str,
        start_date: str,
        end_date: str
    ) -> List[Dict[str, Any]]:
        """
        Get geographic performance metrics.
        
        Args:
            customer_id: The Google Ads customer ID.
            start_date: Start date in YYYY-MM-DD format.
            end_date: End date in YYYY-MM-DD format.
            
        Returns:
            List of dictionaries containing geographic metrics.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = f"""
            SELECT
                geographic_view.country_criterion_id,
                geographic_view.location_type,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions,
                metrics.ctr
            FROM geographic_view
            WHERE segments.date BETWEEN '{start_date}' AND '{end_date}'
            ORDER BY metrics.impressions DESC
            LIMIT 50
        """
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            geo_data = []
            for batch in response:
                for row in batch.results:
                    geo_view = row.geographic_view
                    metrics = row.metrics
                    
                    geo_data.append({
                        "country_id": geo_view.country_criterion_id,
                        "location_type": geo_view.location_type.name,
                        "impressions": metrics.impressions,
                        "clicks": metrics.clicks,
                        "cost": metrics.cost_micros / 1_000_000,
                        "conversions": metrics.conversions,
                        "ctr": round(metrics.ctr * 100, 2),
                    })
            
            return geo_data
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise

    def get_search_terms_report(
        self,
        customer_id: str,
        start_date: str,
        end_date: str
    ) -> List[Dict[str, Any]]:
        """
        Get search terms report (actual user queries).
        
        Args:
            customer_id: The Google Ads customer ID.
            start_date: Start date in YYYY-MM-DD format.
            end_date: End date in YYYY-MM-DD format.
            
        Returns:
            List of dictionaries containing search term metrics.
        """
        ga_service = self.client.get_service("GoogleAdsService")
        
        query = f"""
            SELECT
                campaign.id,
                campaign.name,
                ad_group.id,
                ad_group.name,
                segments.search_term_match_type,
                segments.search_term,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions,
                metrics.ctr
            FROM search_term_view
            WHERE segments.date BETWEEN '{start_date}' AND '{end_date}'
            ORDER BY metrics.clicks DESC
            LIMIT 100
        """
        
        try:
            response = ga_service.search_stream(customer_id=customer_id, query=query)
            
            search_terms = []
            for batch in response:
                for row in batch.results:
                    campaign = row.campaign
                    ad_group = row.ad_group
                    segments = row.segments
                    metrics = row.metrics
                    
                    search_terms.append({
                        "campaign_id": campaign.id,
                        "campaign_name": campaign.name,
                        "ad_group_id": ad_group.id,
                        "ad_group_name": ad_group.name,
                        "search_term": segments.search_term,
                        "match_type": segments.search_term_match_type.name,
                        "impressions": metrics.impressions,
                        "clicks": metrics.clicks,
                        "cost": metrics.cost_micros / 1_000_000,
                        "conversions": metrics.conversions,
                        "ctr": round(metrics.ctr * 100, 2),
                    })
            
            return search_terms
        except GoogleAdsException as ex:
            print(f"Request failed with status {ex.error.code().name}")
            raise

    @staticmethod
    def get_last_30_days() -> tuple[str, str]:
        """Get date range for last 30 days."""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        return start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d")

    @staticmethod
    def get_last_7_days() -> tuple[str, str]:
        """Get date range for last 7 days."""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)
        return start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d")
