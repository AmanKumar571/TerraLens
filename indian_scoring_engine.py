# indian_scoring_engine.py - Investment scoring for Indian real estate
import pandas as pd
import numpy as np
from database_setup import IndianRealEstateDB
import config

class IndianInvestmentScoringEngine:
    """Calculates investment scores for Indian properties"""
    
    def __init__(self):
        self.db = IndianRealEstateDB()
        self.weights = config.SCORING_WEIGHTS
    
    def calculate_all_scores(self):
        """Calculate investment scores for all Indian properties"""
        print("🧮 Calculating investment scores for Indian properties...")
        
        # Load property data with neighborhood info
        query = '''
        SELECT p.*, n.population, n.literacy_rate, n.avg_income, n.connectivity_score,
               n.metro_connectivity, n.it_companies_count, n.safety_rating
        FROM properties p
        LEFT JOIN neighborhoods n ON p.city = n.city
        '''
        
        df = pd.read_sql_query(query, self.db.conn)
        
        if df.empty:
            print("No data available for scoring")
            return None
        
        # Calculate individual score components
        df = self._calculate_location_score(df)
        df = self._calculate_value_score(df)
        df = self._calculate_growth_potential_score(df)
        df = self._calculate_infrastructure_score(df)
        
        # Calculate final composite score
        df = self._calculate_final_score(df)
        
        # Generate investment recommendations
        df = self._generate_indian_recommendations(df)
        
        # Save scores to database
        self._save_scores_to_db(df)
        
        print(f"✅ Calculated scores for {len(df)} Indian properties")
        return df
    
    def _calculate_location_score(self, df):
        """Calculate location score for Indian properties"""
        location_score = np.zeros(len(df))
        
        # Metro connectivity (40% of location score - critical in Indian cities)
        metro_scores = df['metro_connectivity'].map({
            'Excellent': 95, 'Good': 80, 'Fair': 60, 'Poor': 30
        }).fillna(50)
        location_score += metro_scores * 0.4
        
        # IT hub proximity (35% of location score - major value driver)
        it_scores = df['it_hub_proximity'].map({
            'Excellent': 90, 'High': 75, 'Medium': 55, 'Low': 35
        }).fillna(50)
        location_score += it_scores * 0.35
        
        # Metro distance factor (25% of location score)
        metro_distance_scores = []
        for distance in df['metro_distance'].fillna(10):
            if distance <= 1.0:
                score = 95
            elif distance <= 3.0:
                score = 80
            elif distance <= 7.0:
                score = 60
            else:
                score = 30
            metro_distance_scores.append(score)
        
        location_score += np.array(metro_distance_scores) * 0.25
        
        df['location_score'] = np.clip(location_score, 0, 100)
        return df
    
    def _calculate_value_score(self, df):
        """Calculate value score for Indian properties"""
        value_score = np.zeros(len(df))
        
        # Price per sqft comparison within city (40% of value score)
        city_psf_medians = df.groupby('city')['price_per_sqft'].median()
        value_component = []
        
        for idx, row in df.iterrows():
            city_median = city_psf_medians[row['city']]
            if row['price_per_sqft'] <= city_median * 0.9:
                # Excellent value - below 90% of median
                score = 90
            elif row['price_per_sqft'] <= city_median:
                # Good value - at or below median
                score = 75
            elif row['price_per_sqft'] <= city_median * 1.2:
                # Fair value - up to 20% above median
                score = 60
            else:
                # Poor value - expensive
                score = 35
            value_component.append(score)
        
        value_score += np.array(value_component) * 0.4
        
        # Carpet area value (30% of value score - larger is better in Indian market)
        area_scores = []
        for area in df['carpet_area'].fillna(800):
            if area >= 1200:
                score = 85  # Large apartments
            elif area >= 900:
                score = 75  # Good size
            elif area >= 600:
                score = 65  # Average size
            else:
                score = 45  # Small apartments
            area_scores.append(score)
        
        value_score += np.array(area_scores) * 0.3
        
        # Builder reputation (30% of value score)
        builder_scores = df['builder_name'].map({
            'Godrej Properties': 90, 'Sobha Limited': 85, 'Brigade Group': 80,
            'Prestige Group': 80, 'DLF Limited': 85, 'Lodha Group': 85,
            'Mahindra Lifespace': 75, 'Puravankara': 75
        }).fillna(60)  # Default for unknown builders
        
        value_score += builder_scores * 0.3
        
        df['value_score'] = np.clip(value_score, 0, 100)
        return df
    
    def _calculate_growth_potential_score(self, df):
        """Calculate growth potential score for Indian properties"""
        growth_score = np.zeros(len(df))
        
        # IT companies concentration (40% of growth score)
        it_company_scores = []
        for count in df['it_companies_count'].fillna(100):
            if count >= 800:
                score = 90  # High IT concentration (Mumbai/Bangalore)
            elif count >= 400:
                score = 80  # Good IT presence (Pune)
            elif count >= 200:
                score = 65  # Moderate IT presence
            else:
                score = 40  # Low IT presence
            it_company_scores.append(score)
        
        growth_score += np.array(it_company_scores) * 0.4
        
        # Average income level (35% of growth score)
        income_scores = []
        for income in df['avg_income'].fillna(35000):
            if income >= 45000:
                score = 85  # High income area
            elif income >= 35000:
                score = 70  # Good income area
            elif income >= 25000:
                score = 55  # Average income area
            else:
                score = 35  # Lower income area
            income_scores.append(score)
        
        growth_score += np.array(income_scores) * 0.35
        
        # City growth potential (25% of growth score)
        city_growth_scores = df['city'].map({
            'Bangalore': 90,  # Highest IT growth
            'Pune': 85,       # Emerging IT hub
            'Mumbai': 75,     # Mature but stable market
        }).fillna(60)
        
        growth_score += city_growth_scores * 0.25
        
        df['growth_potential'] = np.clip(growth_score, 0, 100)
        return df
    
    def _calculate_infrastructure_score(self, df):
        """Calculate infrastructure score for Indian properties"""
        infrastructure_score = np.zeros(len(df))
        
        # Connectivity score (50% of infrastructure score)
        connectivity_component = df['connectivity_score'].fillna(70) * 0.5
        infrastructure_score += connectivity_component
        
        # Safety rating (30% of infrastructure score)
        safety_component = (df['safety_rating'].fillna(7.0) / 10 * 100) * 0.3
        infrastructure_score += safety_component
        
        # Literacy rate (20% of infrastructure score - indicates area development)
        literacy_component = df['literacy_rate'].fillna(80) * 0.2
        infrastructure_score += literacy_component
        
        df['infrastructure_score'] = np.clip(infrastructure_score, 0, 100)
        return df
    
    def _calculate_final_score(self, df):
        """Calculate final composite investment score"""
        final_scores = (
            df['location_score'] * self.weights['location'] +
            df['value_score'] * self.weights['value'] +
            df['growth_potential'] * self.weights['growth_potential'] +
            df['infrastructure_score'] * self.weights['infrastructure']
        )
        
        df['total_score'] = np.clip(final_scores, 0, 100)
        return df
    
    def _generate_indian_recommendations(self, df):
        """Generate investment recommendations for Indian market"""
        recommendations = []
        reasons = []
        
        for idx, row in df.iterrows():
            score = row['total_score']
            city = row['city']
            locality = row.get('locality', 'Unknown')
            
            if score >= 85:
                recommendation = "Strong Buy"
                reason = f"Excellent investment in {city} {locality} with high growth potential and superior location"
            elif score >= 75:
                recommendation = "Buy"
                reason = f"Good investment opportunity in {city} with solid fundamentals"
            elif score >= 65:
                recommendation = "Consider"
                reason = f"Moderate potential in {city}, analyze specific location factors"
            elif score >= 50:
                recommendation = "Hold/Wait"
                reason = f"Below-average opportunity in {city}, wait for better options"
            else:
                recommendation = "Avoid"
                reason = f"Poor investment metrics for {city} location"
            
            recommendations.append(recommendation)
            reasons.append(reason)
        
        df['recommendation'] = recommendations
        df['reason'] = reasons
        
        # Calculate ROI estimates for Indian market
        df['roi_estimate'] = np.where(
            df['total_score'] >= 85, 15.0,  # 15% ROI for excellent properties
            np.where(df['total_score'] >= 75, 12.0,  # 12% ROI for good properties
            np.where(df['total_score'] >= 65, 9.0,   # 9% ROI for moderate properties
            np.where(df['total_score'] >= 50, 6.0, 3.0))))  # Lower ROI for poor properties
        
        return df
    
    def _save_scores_to_db(self, df):
        """Save calculated scores to database"""
        print("💾 Saving investment scores to database...")
        
        for idx, row in df.iterrows():
            try:
                self.db.cursor.execute('''
                    INSERT OR REPLACE INTO investment_scores 
                    (property_id, location_score, value_score, growth_potential, 
                     infrastructure_score, total_score, recommendation, roi_estimate)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    row['id'],
                    row['location_score'],
                    row['value_score'],
                    row['growth_potential'],
                    row['infrastructure_score'],
                    row['total_score'],
                    row['recommendation'],
                    row['roi_estimate']
                ))
            except Exception as e:
                print(f"Error saving score for property {row['id']}: {e}")
        
        self.db.conn.commit()
        print("✅ Investment scores saved successfully!")
    
    def get_top_indian_investments(self, limit=10):
        """Get top-rated Indian investment properties"""
        query = '''
        SELECT p.title, p.city, p.locality, p.price, p.carpet_area,
               s.total_score, s.recommendation, s.location_score,
               s.value_score, s.growth_potential, s.roi_estimate
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        ORDER BY s.total_score DESC
        LIMIT ?
        '''
        
        return pd.read_sql_query(query, self.db.conn, params=[limit])