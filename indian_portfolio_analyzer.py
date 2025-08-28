# indian_portfolio_analyzer.py - Portfolio analysis for Indian market
import pandas as pd
from database_setup import IndianRealEstateDB

class IndianPortfolioAnalyzer:
    """Analyzes Indian real estate investment portfolio"""
    
    def __init__(self):
        self.db = IndianRealEstateDB()
    
    def generate_indian_investment_report(self):
        """Generate comprehensive Indian investment analysis"""
        print("📊 Generating Indian investment portfolio report...")
        
        # Load scored properties
        query = '''
        SELECT p.*, s.total_score, s.recommendation, s.location_score,
               s.value_score, s.growth_potential, s.roi_estimate
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        ORDER BY s.total_score DESC
        '''
        
        df = pd.read_sql_query(query, self.db.conn)
        
        if df.empty:
            print("No scored properties found")
            return None
        
        report = {
            'total_properties': len(df),
            'strong_buy': len(df[df['recommendation'] == 'Strong Buy']),
            'buy': len(df[df['recommendation'] == 'Buy']),
            'consider': len(df[df['recommendation'] == 'Consider']),
            'hold_wait': len(df[df['recommendation'] == 'Hold/Wait']),
            'avoid': len(df[df['recommendation'] == 'Avoid']),
            'avg_score': df['total_score'].mean(),
            'avg_roi': df['roi_estimate'].mean(),
            'top_properties': df.head(10),
            'city_analysis': self._analyze_by_indian_city(df),
            'price_range_analysis': self._analyze_by_indian_price_range(df)
        }
        
        return report
    
    def _analyze_by_indian_city(self, df):
        """Analyze investment opportunities by Indian city"""
        city_analysis = df.groupby('city').agg({
            'total_score': 'mean',
            'price': 'mean',
            'roi_estimate': 'mean',
            'recommendation': lambda x: x.value_counts().index[0] if len(x) > 0 else 'N/A'
        }).round(2)
        
        city_analysis.columns = ['avg_score', 'avg_price_inr', 'avg_roi', 'common_recommendation']
        city_analysis['avg_price_lakhs'] = city_analysis['avg_price_inr'] / 100000
        
        return city_analysis.sort_values('avg_score', ascending=False)
    
    def _analyze_by_indian_price_range(self, df):
        """Analyze investment opportunities by Indian price range"""
        df['price_lakhs'] = df['price'] / 100000
        df['price_range'] = pd.cut(df['price_lakhs'], 
                                 bins=[0, 50, 100, 200, 500],
                                 labels=['<₹50L', '₹50L-₹1Cr', '₹1Cr-₹2Cr', '>₹2Cr'])
        
        price_analysis = df.groupby('price_range').agg({
            'total_score': 'mean',
            'roi_estimate': 'mean',
            'recommendation': lambda x: x.value_counts().index[0] if len(x) > 0 else 'N/A',
            'id': 'count'
        }).round(2)
        
        price_analysis.columns = ['avg_score', 'avg_roi', 'common_recommendation', 'property_count']
        return price_analysis