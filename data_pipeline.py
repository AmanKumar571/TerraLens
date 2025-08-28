# data_pipeline.py - Main pipeline orchestrator
from indian_data_collectors import IndianPropertyCollector, IndianDemographicsCollector
from database_setup import IndianRealEstateDB
import config
import time


class IndianDataPipeline:
    """Orchestrates complete data collection for Indian real estate"""
    
    def __init__(self):
        self.property_collector = IndianPropertyCollector()
        self.demographics_collector = IndianDemographicsCollector()
        self.db = IndianRealEstateDB()
    
    def collect_all_data(self, cities=None):
        """Run complete data collection pipeline"""
        if cities is None:
            cities = [city_data['city'] for city_data in config.TARGET_CITIES]
        
        print("🇮🇳 Starting Indian PropTech data collection pipeline...")
        total_properties = 0
        
        for city in cities:
            print(f"\n📍 Processing {city}...")
            
            # 1. Collect property data
            properties_count = self.property_collector.collect_properties_by_city(
                city, config.COLLECTION_CONFIG['MAX_PROPERTIES_PER_CITY']
            )
            total_properties += properties_count
            
            # 2. Collect demographic data
            self.demographics_collector.collect_locality_data(city)
            
            # 3. Respectful delay between cities
            time.sleep(config.COLLECTION_CONFIG['REQUEST_DELAY'])
        
        print(f"\n🎉 Data collection complete")
        print(f"📊 Total properties collected: {total_properties}")
        print(f"🏙️ Cities processed: {len(cities)}")
        
        return total_properties