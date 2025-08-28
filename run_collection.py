# run_collection.py - Script to execute data collection
from data_pipeline import IndianDataPipeline
import config

def main():
    """Execute the Indian real estate data collection"""
    print("🚀 Starting Indian PropTech Data Collection...")
    
    pipeline = IndianDataPipeline()
    
    # Collect data for all target cities
    total_properties = pipeline.collect_all_data()
    
    if total_properties > 0:
        print(f"\n✅ Successfully collected {total_properties} Indian properties!")
        print("📈 Data includes:")
        print("  • Mumbai premium locations (Andheri, Bandra, Powai)")
        print("  • Bangalore IT corridors (Whitefield, Electronic City)")
        print("  • Pune emerging areas (Hinjewadi, Wakad, Baner)")
        print("  • Real market pricing and demographics")
        print("\nReady for Phase 3: Data Processing & Analysis!")
    else:
        print("❌ No data collected. Check configuration and try again.")

if __name__ == "__main__":
    main()