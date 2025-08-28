# database_setup.py - Creates SQLite database for Indian real estate
import sqlite3
import os
from datetime import datetime

class IndianRealEstateDB:
    def __init__(self, db_path="indian_proptech.db"):
        """Initialize database connection and create tables for Indian properties"""
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.create_tables()
    
    def create_tables(self):
        """Create all necessary tables for Indian real estate analysis"""
        
        # Indian properties table with market-specific fields
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS properties (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                property_id TEXT UNIQUE,
                title TEXT,
                address TEXT,
                city TEXT,
                state TEXT,
                pincode TEXT,
                price INTEGER,
                price_per_sqft INTEGER,
                carpet_area INTEGER,
                bedrooms INTEGER,
                bathrooms INTEGER,
                property_type TEXT,
                property_age TEXT,
                builder_name TEXT,
                locality TEXT,
                metro_distance REAL,
                it_hub_proximity TEXT,
                latitude REAL,
                longitude REAL,
                source TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Indian neighborhoods/localities data
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS neighborhoods (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                locality_name TEXT,
                city TEXT,
                state TEXT,
                pincode TEXT,
                population INTEGER,
                literacy_rate REAL,
                avg_income INTEGER,
                connectivity_score INTEGER,
                metro_connectivity TEXT,
                it_companies_count INTEGER,
                schools_count INTEGER,
                hospitals_count INTEGER,
                safety_rating REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Investment scores table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS investment_scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                property_id INTEGER,
                location_score REAL,
                value_score REAL,
                growth_potential REAL,
                infrastructure_score REAL,
                total_score REAL,
                recommendation TEXT,
                roi_estimate REAL,
                calculated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (property_id) REFERENCES properties (id)
            )
        ''')
        
        # Data collection logs
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS data_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_name TEXT,
                city TEXT,
                records_collected INTEGER,
                status TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.conn.commit()
        print("✅ Indian real estate database tables created successfully!")
    
    def insert_property(self, property_data):
        """Insert Indian property data into database"""
        try:
            self.cursor.execute('''
                INSERT OR REPLACE INTO properties 
                (property_id, title, address, city, state, pincode, price, price_per_sqft,
                carpet_area, bedrooms, bathrooms, property_type, property_age, builder_name, 
                locality, metro_distance, it_hub_proximity, source)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', property_data)
            self.conn.commit()
            return self.cursor.lastrowid
        except Exception as e:
            print(f"Error inserting property: {e}")
            return None
    
    def close(self):
        """Close database connection"""
        self.conn.close()
