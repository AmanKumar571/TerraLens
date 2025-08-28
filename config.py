# config.py - Configuration for Indian PropTech system
import os
from dotenv import load_dotenv

load_dotenv()

# No paid APIs needed - all free sources
COLLECTION_CONFIG = {
    'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'REQUEST_DELAY': 2,  # Respectful delay between requests
    'MAX_PROPERTIES_PER_CITY': 25,
    'TIMEOUT': 10
}

# Database settings
DATABASE_PATH = "indian_proptech.db"

# Indian market investment scoring weights
SCORING_WEIGHTS = {
    'location': 0.35,        # Higher weight for location in Indian cities
    'value': 0.25,           # Price vs market comparison
    'growth_potential': 0.25, # IT hub proximity, infrastructure development  
    'infrastructure': 0.15   # Metro, schools, hospitals
}

# Target Indian cities for real estate analysis
TARGET_CITIES = [
    {
        'city': 'Mumbai', 
        'state': 'Maharashtra',
        'localities': ['Andheri', 'Bandra', 'Powai', 'Thane', 'Navi Mumbai']
    },
    {
        'city': 'Bangalore', 
        'state': 'Karnataka',
        'localities': ['Whitefield', 'Electronic City', 'Koramangala', 'Indiranagar', 'Hebbal']
    },
    {
        'city': 'Pune', 
        'state': 'Maharashtra',
        'localities': ['Hinjewadi', 'Wakad', 'Baner', 'Kharadi', 'Hadapsar']
    }
]

