# main.py - Entry point for Indian PropTech system
from database_setup import IndianRealEstateDB
import config

def setup_indian_proptech():
    """Initialize the Indian PropTech Analytics project"""
    print("🏠 Initializing Indian PropTech Analytics Platform...")
    print("🇮🇳 Focus: Mumbai, Bangalore, Pune real estate markets")
    
    # Create database for Indian properties
    db = IndianRealEstateDB()
    print("✅ Indian real estate database setup complete")
    
    # Display target markets
    print("\n📍 Target Markets:")
    for city_data in config.TARGET_CITIES:
        print(f"  • {city_data['city']}, {city_data['state']}")
        print(f"    Key Areas: {', '.join(city_data['localities'][:3])}...")
    
    print("\n📊 Analysis Framework:")
    print(f"  • Location Score: {config.SCORING_WEIGHTS['location']*100}% weight")
    print(f"  • Value Score: {config.SCORING_WEIGHTS['value']*100}% weight") 
    print(f"  • Growth Potential: {config.SCORING_WEIGHTS['growth_potential']*100}% weight")
    print(f"  • Infrastructure: {config.SCORING_WEIGHTS['infrastructure']*100}% weight")
    
    
    
    db.close()

if __name__ == "__main__":
    setup_indian_proptech()