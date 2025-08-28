# run_excel_generation.py - Generate Indian Excel dashboards
from indian_excel_generator import IndianExcelDashboardGenerator

def main():
    """Generate Indian real estate Excel dashboards"""
    print("🔄 Starting Indian Excel dashboard generation...")
    
    generator = IndianExcelDashboardGenerator()
    
    # Create comprehensive Indian real estate dashboard
    dashboard_file = generator.create_indian_investment_dashboard()
    
    print(f"✅ Indian real estate dashboard ready: {dashboard_file}")
    print("📊 Dashboard includes:")
    print("  - 🇮🇳 Indian Market Summary (Mumbai, Bangalore, Pune)")
    print("  - 🏠 Property Analysis with Indian pricing (₹ Lakhs)")
    print("  - 🏙️ City Comparison (IT hubs, metro connectivity)")
    print("  - 💰 Investment Strategy for Indian market")
    print("  - 📈 Market Insights and prime zones")
    print("\n🎯 Key Features:")
    print("  • Prices in Indian Rupees (₹ Lakhs)")
    print("  • Metro distance and IT hub proximity")
    print("  • Builder reputation analysis")
    print("  • ROI estimates for Indian market (9-15%)")
    

if __name__ == "__main__":
    main()