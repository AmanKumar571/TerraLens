# run_tableau_export.py - Execute Indian Tableau data export
from indian_tableau_export import IndianTableauExporter

def main():
    """Run Indian Tableau data export"""
    
    print("🔄 Starting Indian Tableau data export...")
    
    # Export all Indian real estate data
    exporter = IndianTableauExporter()
    data_folder = exporter.export_all_indian_data()
    
    print(f"\n✅ Indian Tableau export complete!")
    print(f"📁 Data files exported to: {data_folder}")
    
    print("\n📊 Indian Market Visualizations Ready:")
    print("  • Mumbai premium market analysis")
    print("  • Bangalore IT corridor mapping") 
    print("  • Pune emerging area insights")
    print("  • Builder performance comparison")
    print("  • Metro connectivity impact analysis")
    
    print("\n🎯 Key Indian Market Features:")
    print("  • Prices in Indian Rupees (₹ Lakhs)")
    print("  • Metro distance and connectivity scores")
    print("  • IT hub proximity analysis")
    print("  • Builder reputation metrics")
    print("  • BHK-wise market preferences")
    
    print("\n📖 See Indian_Tableau_Guide.md for detailed instructions")
    print("Ready for Phase 7: System Integration!")

if __name__ == "__main__":
    main()
