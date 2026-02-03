"""
Google Ads API Professional Implementation
Main entry point demonstrating best practices for Google Ads API integration.
"""

from config import GoogleAdsConfig
from services import CampaignService, CustomerService, ReportService
from google.ads.googleads.errors import GoogleAdsException


def main():
    """Main application entry point."""
    print("Google Ads API - Professional Implementation\n")
    
    # Initialize configuration
    try:
        config = GoogleAdsConfig()
        client = config.get_client()
        print("✓ Successfully authenticated with Google Ads API\n")
    except FileNotFoundError as e:
        print(f"❌ Configuration Error: {e}")
        print("\nPlease follow these steps:")
        print("1. Copy google-ads.yaml.example to google-ads.yaml")
        print("2. Fill in your API credentials")
        print("3. Run the application again")
        return
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return
    
    # Initialize services
    customer_service = CustomerService(client)
    campaign_service = CampaignService(client)
    report_service = ReportService(client)
    
    try:
        # Example 1: List accessible customers
        print("=" * 60)
        print("Listing Accessible Customer Accounts")
        print("=" * 60)
        customers = customer_service.list_accessible_customers()
        for idx, customer in enumerate(customers, 1):
            customer_id = customer.split("/")[-1]
            print(f"{idx}. Customer ID: {customer_id}")
        
        if not customers:
            print("No customer accounts found.")
            return
        
        # Use first customer for demo (in production, let user select)
        customer_id = customers[0].split("/")[-1]
        print(f"\nUsing Customer ID: {customer_id}\n")
        
        # Example 2: Get customer information
        print("=" * 60)
        print("Customer Account Information")
        print("=" * 60)
        customer_info = customer_service.get_customer_info(customer_id)
        for key, value in customer_info.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
        
        # Example 3: List campaigns
        print("\n" + "=" * 60)
        print("Active Campaigns")
        print("=" * 60)
        campaigns = campaign_service.list_campaigns(customer_id, status_filter="ENABLED")
        
        if campaigns:
            for campaign in campaigns[:5]:  # Show first 5
                print(f"\nCampaign: {campaign['name']}")
                print(f"  ID: {campaign['id']}")
                print(f"  Status: {campaign['status']}")
                print(f"  Type: {campaign['type']}")
                print(f"  Impressions: {campaign['impressions']:,}")
                print(f"  Clicks: {campaign['clicks']:,}")
                print(f"  Cost: ${campaign['cost']:,.2f}")
                print(f"  Conversions: {campaign['conversions']}")
        else:
            print("No active campaigns found.")
        
        # Example 4: Get performance report for last 7 days
        print("\n" + "=" * 60)
        print("Campaign Performance (Last 7 Days)")
        print("=" * 60)
        start_date, end_date = report_service.get_last_7_days()
        print(f"Date Range: {start_date} to {end_date}\n")
        
        performance = report_service.get_campaign_performance(
            customer_id,
            start_date,
            end_date
        )
        
        if performance:
            for perf in performance[:3]:  # Show top 3
                print(f"\nCampaign: {perf['campaign_name']}")
                print(f"  Impressions: {perf['impressions']:,}")
                print(f"  Clicks: {perf['clicks']:,}")
                print(f"  CTR: {perf['ctr']}%")
                print(f"  Cost: ${perf['cost']:,.2f}")
                print(f"  Conversions: {perf['conversions']}")
                print(f"  Conversion Rate: {perf['conversion_rate']}%")
        
        print("\n" + "=" * 60)
        print("✓ Google Ads API integration completed successfully!")
        print("=" * 60)
        
    except GoogleAdsException as ex:
        print(f"\n❌ Google Ads API Error:")
        GoogleAdsConfig.handle_google_ads_exception(ex)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()
