"""
Practical Examples - Google Ads API Usage
Run these examples to work with your Google Ads account
"""

from config import GoogleAdsConfig
from services import CampaignService, CustomerService, ReportService
from google.ads.googleads.errors import GoogleAdsException


def example_1_list_all_accounts():
    """Example 1: List all accessible customer accounts"""
    print("\n" + "="*60)
    print("EXAMPLE 1: List All Customer Accounts")
    print("="*60)
    
    config = GoogleAdsConfig()
    client = config.get_client()
    customer_service = CustomerService(client)
    
    customers = customer_service.list_accessible_customers()
    print(f"\nFound {len(customers)} customer accounts:\n")
    
    for idx, customer in enumerate(customers, 1):
        customer_id = customer.split("/")[-1]
        print(f"{idx}. Customer ID: {customer_id}")
        
        # Get detailed info for each account
        info = customer_service.get_customer_info(customer_id)
        print(f"   Name: {info.get('name', 'N/A')}")
        print(f"   Currency: {info.get('currency', 'N/A')}")
        print(f"   Status: {info.get('status', 'N/A')}\n")
    
    return customers


def example_2_list_all_campaigns(customer_id: str):
    """Example 2: List all campaigns (active, paused, and removed)"""
    print("\n" + "="*60)
    print("EXAMPLE 2: List All Campaigns")
    print("="*60)
    
    config = GoogleAdsConfig()
    client = config.get_client()
    campaign_service = CampaignService(client)
    
    # Get all campaigns (no filter)
    campaigns = campaign_service.list_campaigns(customer_id)
    
    if not campaigns:
        print("\n⚠️  No campaigns found. Create one in your Google Ads account first!")
        return []
    
    print(f"\nFound {len(campaigns)} campaigns:\n")
    
    for campaign in campaigns:
        print(f"Campaign: {campaign['name']}")
        print(f"  ID: {campaign['id']}")
        print(f"  Status: {campaign['status']}")
        print(f"  Type: {campaign['type']}")
        print(f"  Impressions: {campaign['impressions']:,}")
        print(f"  Clicks: {campaign['clicks']:,}")
        print(f"  Cost: ${campaign['cost']:,.2f}")
        print(f"  Conversions: {campaign['conversions']}")
        print()
    
    return campaigns


def example_3_get_performance_last_30_days(customer_id: str):
    """Example 3: Get campaign performance for last 30 days"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Campaign Performance (Last 30 Days)")
    print("="*60)
    
    config = GoogleAdsConfig()
    client = config.get_client()
    report_service = ReportService(client)
    
    start_date, end_date = report_service.get_last_30_days()
    print(f"\nDate Range: {start_date} to {end_date}\n")
    
    performance = report_service.get_campaign_performance(
        customer_id,
        start_date,
        end_date
    )
    
    if not performance:
        print("⚠️  No performance data found for this period.")
        return []
    
    print(f"Found {len(performance)} campaigns with data:\n")
    
    for perf in performance:
        print(f"Campaign: {perf['campaign_name']}")
        print(f"  Status: {perf['status']}")
        print(f"  Impressions: {perf['impressions']:,}")
        print(f"  Clicks: {perf['clicks']:,}")
        print(f"  CTR: {perf['ctr']}%")
        print(f"  Cost: ${perf['cost']:,.2f}")
        print(f"  Avg CPC: ${perf['avg_cpc']:,.2f}")
        print(f"  Conversions: {perf['conversions']}")
        print(f"  Conversion Rate: {perf['conversion_rate']}%")
        print(f"  Cost/Conversion: ${perf['cost_per_conversion']:,.2f}")
        print()
    
    return performance


def example_4_create_campaign(customer_id: str):
    """Example 4: Create a new Search campaign"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Create New Campaign")
    print("="*60)
    
    config = GoogleAdsConfig()
    client = config.get_client()
    campaign_service = CampaignService(client)
    
    campaign_name = input("\nEnter campaign name (or press Enter for 'Test Campaign'): ").strip()
    if not campaign_name:
        campaign_name = "Test Campaign - Python API"
    
    budget_input = input("Enter daily budget in $ (or press Enter for $10): ").strip()
    if not budget_input:
        budget_micros = 10_000_000  # $10
    else:
        budget_micros = int(float(budget_input) * 1_000_000)
    
    print(f"\nCreating campaign:")
    print(f"  Name: {campaign_name}")
    print(f"  Budget: ${budget_micros / 1_000_000:.2f} per day")
    print(f"  Type: SEARCH")
    print(f"  Status: PAUSED (you can enable it later)\n")
    
    confirm = input("Create this campaign? (y/n): ").strip().lower()
    
    if confirm == 'y':
        try:
            campaign_resource = campaign_service.create_campaign(
                customer_id=customer_id,
                campaign_name=campaign_name,
                budget_amount_micros=budget_micros,
                channel_type="SEARCH"
            )
            print(f"\n✅ Campaign created successfully!")
            print(f"Resource name: {campaign_resource}")
        except GoogleAdsException as ex:
            print(f"\n❌ Failed to create campaign:")
            GoogleAdsConfig.handle_google_ads_exception(ex)
    else:
        print("\n❌ Campaign creation cancelled.")


def example_5_pause_or_enable_campaign(customer_id: str):
    """Example 5: Pause or enable a campaign"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Pause or Enable Campaign")
    print("="*60)
    
    config = GoogleAdsConfig()
    client = config.get_client()
    campaign_service = CampaignService(client)
    
    # List campaigns first
    campaigns = campaign_service.list_campaigns(customer_id)
    
    if not campaigns:
        print("\n⚠️  No campaigns found.")
        return
    
    print("\nAvailable campaigns:\n")
    for idx, campaign in enumerate(campaigns, 1):
        print(f"{idx}. {campaign['name']} (ID: {campaign['id']}) - Status: {campaign['status']}")
    
    choice = input("\nEnter campaign number to modify: ").strip()
    
    try:
        campaign_idx = int(choice) - 1
        selected_campaign = campaigns[campaign_idx]
        
        print(f"\nSelected: {selected_campaign['name']}")
        print(f"Current Status: {selected_campaign['status']}")
        
        action = input("\nChoose action (1=Enable, 2=Pause): ").strip()
        
        if action == "1":
            new_status = "ENABLED"
        elif action == "2":
            new_status = "PAUSED"
        else:
            print("Invalid choice.")
            return
        
        campaign_service.update_campaign_status(
            customer_id=customer_id,
            campaign_id=str(selected_campaign['id']),
            status=new_status
        )
        print(f"\n✅ Campaign status updated to: {new_status}")
        
    except (ValueError, IndexError):
        print("Invalid selection.")
    except GoogleAdsException as ex:
        print(f"\n❌ Failed to update campaign:")
        GoogleAdsConfig.handle_google_ads_exception(ex)


def example_6_get_keyword_performance(customer_id: str):
    """Example 6: Get keyword performance report"""
    print("\n" + "="*60)
    print("EXAMPLE 6: Keyword Performance Report")
    print("="*60)
    
    config = GoogleAdsConfig()
    client = config.get_client()
    report_service = ReportService(client)
    
    start_date, end_date = report_service.get_last_30_days()
    print(f"\nDate Range: {start_date} to {end_date}\n")
    
    keywords = report_service.get_keyword_performance(
        customer_id,
        start_date,
        end_date
    )
    
    if not keywords:
        print("⚠️  No keyword data found. Make sure you have Search campaigns with keywords.")
        return []
    
    print(f"Found {len(keywords)} keywords with data:\n")
    print(f"{'Keyword':<30} {'Match':<10} {'QS':<5} {'Clicks':<8} {'CTR':<8} {'Cost':<10}")
    print("-" * 75)
    
    for kw in keywords[:20]:  # Show top 20
        print(f"{kw['keyword_text']:<30} {kw['match_type']:<10} {kw['quality_score']:<5} "
              f"{kw['clicks']:<8} {kw['ctr']:<8}% ${kw['cost']:<9.2f}")
    
    return keywords


def main():
    """Main menu for examples"""
    print("\n" + "="*60)
    print("GOOGLE ADS API - PRACTICAL EXAMPLES")
    print("="*60)
    print("\nAvailable Examples:")
    print("1. List all customer accounts")
    print("2. List all campaigns")
    print("3. Get performance report (last 30 days)")
    print("4. Create a new campaign")
    print("5. Pause or enable a campaign")
    print("6. Get keyword performance report")
    print("0. Run all examples (read-only)")
    
    choice = input("\nSelect example (0-6): ").strip()
    
    try:
        # Get customer accounts first
        config = GoogleAdsConfig()
        client = config.get_client()
        customer_service = CustomerService(client)
        customers = customer_service.list_accessible_customers()
        
        if not customers:
            print("\n❌ No customer accounts found.")
            return
        
        # Use first customer by default
        customer_id = customers[0].split("/")[-1]
        
        if len(customers) > 1:
            print(f"\nUsing Customer ID: {customer_id}")
            print(f"(Found {len(customers)} accounts total)")
        
        # Run selected example
        if choice == "1":
            example_1_list_all_accounts()
        elif choice == "2":
            example_2_list_all_campaigns(customer_id)
        elif choice == "3":
            example_3_get_performance_last_30_days(customer_id)
        elif choice == "4":
            example_4_create_campaign(customer_id)
        elif choice == "5":
            example_5_pause_or_enable_campaign(customer_id)
        elif choice == "6":
            example_6_get_keyword_performance(customer_id)
        elif choice == "0":
            print("\n📊 Running all read-only examples...\n")
            example_1_list_all_accounts()
            example_2_list_all_campaigns(customer_id)
            example_3_get_performance_last_30_days(customer_id)
            example_6_get_keyword_performance(customer_id)
        else:
            print("Invalid choice.")
        
        print("\n" + "="*60)
        print("✅ Example completed!")
        print("="*60)
        
    except GoogleAdsException as ex:
        print(f"\n❌ Google Ads API Error:")
        GoogleAdsConfig.handle_google_ads_exception(ex)
    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()
