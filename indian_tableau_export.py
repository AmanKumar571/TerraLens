# indian_tableau_export.py - Export Indian real estate data for Tableau
import pandas as pd
import csv
import json
from database_setup import IndianRealEstateDB

class IndianTableauExporter:
    """Exports Indian real estate data in Tableau-friendly formats"""
    
    def __init__(self):
        self.db = IndianRealEstateDB()
        self.export_folder = "indian_tableau_data"
        
    def export_all_indian_data(self):
        """Export all Indian datasets for Tableau"""
        print("📤 Exporting Indian real estate data for Tableau...")
        
        import os
        if not os.path.exists(self.export_folder):
            os.makedirs(self.export_folder)
        
        # Export main Indian datasets
        self._export_indian_properties_with_scores()
        self._export_indian_city_analysis()
        self._export_indian_market_trends()
        self._export_indian_investment_summary()
        self._export_indian_locality_data()
        
        # Create Indian Tableau guide
        self._create_indian_tableau_guide()
        
        print("✅ Indian Tableau data export complete!")
        return self.export_folder
    
    def _export_indian_properties_with_scores(self):
        """Export Indian properties with investment scores"""
        query = '''
        SELECT p.id, p.property_id, p.title, p.city, p.state, p.locality, p.pincode,
               p.price, p.price_per_sqft, p.carpet_area, p.bedrooms, p.bathrooms,
               p.property_type, p.property_age, p.builder_name, p.metro_distance,
               p.it_hub_proximity, p.source,
               s.location_score, s.value_score, s.growth_potential, s.infrastructure_score,
               s.total_score, s.recommendation, s.roi_estimate,
               n.population, n.literacy_rate, n.avg_income, n.connectivity_score,
               n.metro_connectivity, n.it_companies_count, n.safety_rating
        FROM properties p
        LEFT JOIN investment_scores s ON p.id = s.property_id
        LEFT JOIN neighborhoods n ON p.city = n.city
        ORDER BY s.total_score DESC
        '''
        
        df = pd.read_sql_query(query, self.db.conn)
        
        # Add calculated fields for Tableau
        df['price_in_lakhs'] = df['price'] / 100000
        df['price_in_crores'] = df['price'] / 10000000
        
        # Price categories for Indian market
        df['price_category'] = pd.cut(df['price_in_lakhs'], 
                                    bins=[0, 50, 100, 200, 500],
                                    labels=['Budget (<₹50L)', 'Mid-Range (₹50L-₹1Cr)', 
                                           'Premium (₹1Cr-₹2Cr)', 'Luxury (>₹2Cr)'])
        
        # BHK categories
        df['bhk_category'] = df['bedrooms'].map({
            1: '1 BHK', 2: '2 BHK', 3: '3 BHK', 4: '4 BHK', 5: '5+ BHK'
        }).fillna('Other')
        
        # Metro accessibility categories
        df['metro_accessibility'] = pd.cut(df['metro_distance'], 
                                         bins=[0, 1, 3, 7, float('inf')],
                                         labels=['Excellent (<1km)', 'Good (1-3km)', 
                                                'Fair (3-7km)', 'Poor (>7km)'])
        
        # Investment grade
        df['investment_grade'] = pd.cut(df['total_score'], 
                                      bins=[0, 50, 65, 75, 85, 100],
                                      labels=['F', 'D', 'C', 'B', 'A'])
        
        # ROI categories
        df['roi_category'] = pd.cut(df['roi_estimate'], 
                                  bins=[0, 6, 9, 12, 15, 20],
                                  labels=['Low (0-6%)', 'Fair (6-9%)', 'Good (9-12%)', 
                                         'Excellent (12-15%)', 'Outstanding (>15%)'])
        
        filename = f"{self.export_folder}/indian_properties_investment_data.csv"
        df.to_csv(filename, index=False)
        print(f"✅ Exported Indian properties data: {filename}")
    
    def _export_indian_city_analysis(self):
        """Export Indian city-level analysis"""
        query = '''
        SELECT p.city, p.state,
               COUNT(*) as total_properties,
               AVG(p.price) as avg_price,
               AVG(p.price_per_sqft) as avg_price_per_sqft,
               AVG(p.carpet_area) as avg_carpet_area,
               AVG(s.total_score) as avg_investment_score,
               AVG(s.roi_estimate) as avg_roi_estimate,
               SUM(CASE WHEN s.recommendation = 'Strong Buy' THEN 1 ELSE 0 END) as strong_buy_count,
               SUM(CASE WHEN s.recommendation = 'Buy' THEN 1 ELSE 0 END) as buy_count,
               MIN(p.price) as min_price,
               MAX(p.price) as max_price,
               AVG(n.avg_income) as avg_area_income,
               AVG(n.connectivity_score) as avg_connectivity,
               AVG(n.it_companies_count) as avg_it_companies,
               AVG(n.safety_rating) as avg_safety_rating
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        LEFT JOIN neighborhoods n ON p.city = n.city
        GROUP BY p.city, p.state
        ORDER BY avg_investment_score DESC
        '''
        
        city_df = pd.read_sql_query(query, self.db.conn)
        
        # Add Indian city characteristics
        city_df['avg_price_lakhs'] = city_df['avg_price'] / 100000
        city_df['min_price_lakhs'] = city_df['min_price'] / 100000
        city_df['max_price_lakhs'] = city_df['max_price'] / 100000
        
        # City classification
        city_df['city_tier'] = city_df['city'].map({
            'Mumbai': 'Tier 1', 'Bangalore': 'Tier 1', 'Delhi': 'Tier 1',
            'Pune': 'Tier 1', 'Chennai': 'Tier 1', 'Hyderabad': 'Tier 1'
        }).fillna('Tier 2')
        
        # Market maturity
        city_df['market_maturity'] = city_df['city'].map({
            'Mumbai': 'Mature', 'Delhi': 'Mature',
            'Bangalore': 'Growing', 'Pune': 'Emerging',
            'Hyderabad': 'Growing', 'Chennai': 'Mature'
        }).fillna('Emerging')
        
        filename = f"{self.export_folder}/indian_city_analysis.csv"
        city_df.to_csv(filename, index=False)
        print(f"✅ Exported Indian city analysis: {filename}")
    
    def _export_indian_market_trends(self):
        """Export Indian market trend analysis"""
        # Property type trends
        type_query = '''
        SELECT p.property_type, p.city, p.bedrooms,
               COUNT(*) as property_count,
               AVG(p.price) as avg_price,
               AVG(s.total_score) as avg_score,
               AVG(s.roi_estimate) as avg_roi,
               AVG(p.price_per_sqft) as avg_psf
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        GROUP BY p.property_type, p.city, p.bedrooms
        ORDER BY avg_score DESC
        '''
        
        type_df = pd.read_sql_query(type_query, self.db.conn)
        type_df['avg_price_lakhs'] = type_df['avg_price'] / 100000
        
        # Builder performance trends
        builder_query = '''
        SELECT p.builder_name, p.city,
               COUNT(*) as properties_count,
               AVG(p.price) as avg_price,
               AVG(s.total_score) as avg_score,
               AVG(s.roi_estimate) as avg_roi
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        WHERE p.builder_name IS NOT NULL
        GROUP BY p.builder_name, p.city
        HAVING COUNT(*) >= 2
        ORDER BY avg_score DESC
        '''
        
        builder_df = pd.read_sql_query(builder_query, self.db.conn)
        builder_df['avg_price_lakhs'] = builder_df['avg_price'] / 100000
        
        # Export both trend files
        type_filename = f"{self.export_folder}/indian_property_type_trends.csv"
        builder_filename = f"{self.export_folder}/indian_builder_performance.csv"
        
        type_df.to_csv(type_filename, index=False)
        builder_df.to_csv(builder_filename, index=False)
        
        print("✅ Exported Indian market trend data")
    
    def _export_indian_investment_summary(self):
        """Export Indian investment summary metrics"""
        # Calculate key metrics
        summary_query = '''
        SELECT 
            COUNT(*) as total_properties,
            AVG(s.total_score) as avg_investment_score,
            SUM(CASE WHEN s.recommendation = 'Strong Buy' THEN 1 ELSE 0 END) as strong_buy_count,
            SUM(CASE WHEN s.recommendation = 'Buy' THEN 1 ELSE 0 END) as buy_count,
            SUM(CASE WHEN s.recommendation = 'Consider' THEN 1 ELSE 0 END) as consider_count,
            AVG(p.price) as avg_price,
            AVG(p.price_per_sqft) as avg_price_per_sqft,
            AVG(s.roi_estimate) as avg_roi,
            COUNT(DISTINCT p.city) as cities_analyzed,
            COUNT(DISTINCT p.builder_name) as builders_covered
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        '''
        
        summary_data = pd.read_sql_query(summary_query, self.db.conn)
        
        # Create summary DataFrame
        summary_metrics = {
            'metric': [
                'Total Properties Analyzed',
                'Average Investment Score',
                'Strong Buy Properties',
                'Buy Properties',
                'Consider Properties',
                'Average Price (₹ Lakhs)',
                'Average Price per SqFt (₹)',
                'Expected Average ROI (%)',
                'Indian Cities Covered',
                'Builders Analyzed',
                'Market Focus',
                'Data Source Period'
            ],
            'value': [
                summary_data['total_properties'].iloc[0],
                f"{summary_data['avg_investment_score'].iloc[0]:.1f}/100",
                summary_data['strong_buy_count'].iloc[0],
                summary_data['buy_count'].iloc[0],
                summary_data['consider_count'].iloc[0],
                f"₹{summary_data['avg_price'].iloc[0]/100000:.1f}L",
                f"₹{summary_data['avg_price_per_sqft'].iloc[0]:.0f}",
                f"{summary_data['avg_roi'].iloc[0]:.1f}%",
                summary_data['cities_analyzed'].iloc[0],
                summary_data['builders_covered'].iloc[0],
                'Mumbai, Bangalore, Pune',
                '2024 Market Data'
            ]
        }
        
        summary_df = pd.DataFrame(summary_metrics)
        filename = f"{self.export_folder}/indian_investment_summary.csv"
        summary_df.to_csv(filename, index=False)
        print("✅ Exported Indian investment summary")
    
    def _export_indian_locality_data(self):
        """Export Indian locality/neighborhood data"""
        query = '''
        SELECT n.locality_name, n.city, n.state, n.pincode,
               n.population, n.literacy_rate, n.avg_income, n.connectivity_score,
               n.metro_connectivity, n.it_companies_count, n.schools_count,
               n.hospitals_count, n.safety_rating,
               COUNT(p.id) as properties_count,
               AVG(p.price) as avg_property_price,
               AVG(s.total_score) as avg_investment_score
        FROM neighborhoods n
        LEFT JOIN properties p ON n.city = p.city
        LEFT JOIN investment_scores s ON p.id = s.property_id
        GROUP BY n.locality_name, n.city, n.state
        ORDER BY avg_investment_score DESC
        '''
        
        locality_df = pd.read_sql_query(query, self.db.conn)
        
        # Add locality classifications
        locality_df['income_level'] = pd.cut(locality_df['avg_income'], 
                                           bins=[0, 30000, 40000, 50000, float('inf')],
                                           labels=['Lower Income', 'Middle Income', 
                                                  'Upper Middle', 'High Income'])
        
        locality_df['development_level'] = pd.cut(locality_df['connectivity_score'], 
                                                bins=[0, 60, 75, 85, 100],
                                                labels=['Developing', 'Fair', 'Good', 'Excellent'])
        
        locality_df['avg_price_lakhs'] = locality_df['avg_property_price'] / 100000
        
        filename = f"{self.export_folder}/indian_locality_analysis.csv"
        locality_df.to_csv(filename, index=False)
        print("✅ Exported Indian locality data")
    
    def _create_indian_tableau_guide(self):
        """Create Tableau guide for Indian real estate data"""
        guide_content = """
# Indian PropTech Analytics - Tableau Visualization Guide

## 🇮🇳 Data Files Overview
1. `indian_properties_investment_data.csv` - Main Indian property dataset with scores
2. `indian_city_analysis.csv` - Mumbai, Bangalore, Pune city metrics
3. `indian_property_type_trends.csv` - BHK-wise and builder analysis
4. `indian_builder_performance.csv` - Builder reputation and performance
5. `indian_investment_summary.csv` - Key portfolio metrics
6. `indian_locality_analysis.csv` - Neighborhood-level insights

## 📊 Recommended Indian Market Dashboards

### Dashboard 1: Indian Market Overview
- **KPI Cards**: Total properties, average score, strong buy count
- **Map**: Properties across Mumbai, Bangalore, Pune with investment scores
- **Bar Chart**: Investment scores by Indian cities
- **Pie Chart**: Recommendation distribution

### Dashboard 2: City Deep Dive
- **Mumbai Focus**: Andheri, Bandra, Powai analysis with metro connectivity
- **Bangalore IT Corridors**: Whitefield, Electronic City growth potential
- **Pune Emerging**: Hinjewadi, Wakad infrastructure development
- **Comparative Charts**: Price per sqft, ROI, and growth metrics

### Dashboard 3: Indian Market Dynamics
- **Metro Connectivity Impact**: Distance vs property values
- **IT Hub Premium**: Properties near tech parks vs others
- **Builder Brand Analysis**: Top Indian developers performance
- **BHK Preference**: 1BHK to 5BHK demand and pricing

### Dashboard 4: Investment Strategy
- **ROI Heatmap**: Expected returns by city and locality
- **Risk-Return Matrix**: Investment grade vs ROI potential
- **Price Trend Analysis**: ₹/sqft trends across markets
- **Portfolio Optimization**: Diversification recommendations

## 🎯 Key Calculated Fields for Indian Market

### Investment Performance
```tableau
// ROI Grade
IF [Roi Estimate] >= 12 THEN "Excellent"
ELSEIF [Roi Estimate] >= 9 THEN "Good" 
ELSEIF [Roi Estimate] >= 6 THEN "Fair"
ELSE "Poor" END

// Price Efficiency (Indian Market)
[Price In Lakhs] / [Carpet Area] * 1000

// Metro Premium
IF [Metro Distance] <= 1 THEN "Premium Location"
ELSEIF [Metro Distance] <= 3 THEN "Good Connectivity"
ELSE "Average Connectivity" END
```

### Market Positioning
```tableau
// City Market Position  
IF [City] = "Mumbai" THEN "Premium Market"
ELSEIF [City] = "Bangalore" THEN "Growth Market"
ELSEIF [City] = "Pune" THEN "Value Market"
ELSE "Emerging Market" END

// IT Hub Proximity Score
CASE [It Hub Proximity]
WHEN "Excellent" THEN 4
WHEN "High" THEN 3
WHEN "Medium" THEN 2
ELSE 1 END
```

## 🎨 Indian Market Color Schemes
- **Cities**: Mumbai (Navy Blue), Bangalore (Orange), Pune (Green)
- **Recommendations**: Strong Buy (Dark Green), Buy (Light Green), Consider (Yellow), Hold/Wait (Orange), Avoid (Red)
- **Price Ranges**: Budget (Blue), Mid-Range (Teal), Premium (Purple), Luxury (Gold)

## 📈 Key Filters for Indian Dashboard
- **City**: Mumbai, Bangalore, Pune selection
- **Price Range**: ₹50L, ₹1Cr, ₹2Cr+ sliders
- **BHK Type**: 1BHK to 5+ BHK multiselect
- **Investment Grade**: A to F grade selection
- **Metro Distance**: 0-1km, 1-3km, 3-7km, >7km
- **Builder**: Top 10 Indian developers filter

## 🗺️ Geographic Analysis Tips
1. **Mumbai**: Focus on Western & Central suburbs, highlight metro lines
2. **Bangalore**: Emphasize IT corridors (ORR, Whitefield, Electronic City)
3. **Pune**: Show emerging areas (Hinjewadi, Baner, Kharadi)
4. **Metro Impact**: Use distance rings to show connectivity premium
5. **IT Hub Mapping**: Highlight tech parks and surrounding properties

## 💡 Indian Market Insights to Highlight
- Metro connectivity adds 15-25% premium to property values
- IT corridor properties appreciate 2-3x faster than other areas
- 2-3 BHK units constitute 65% of market demand
- Premium builders command 10-15% price premium
- Bangalore leads in growth potential, Mumbai in stability

## 🚀 Dashboard Interactivity
- **Drill-down**: City → Locality → Individual properties
- **Cross-filtering**: Select city to filter all charts
- **Parameter controls**: Adjust scoring weights dynamically
- **Tooltips**: Show builder info, metro distance, IT proximity
- **Actions**: Click property to highlight on map

## 📱 Mobile Optimization
- Simplified city comparison view
- Key metrics cards for mobile screens
- Touch-friendly filters and selections
- Responsive layouts for tablets

This guide helps create compelling visualizations showcasing Indian real estate investment opportunities with cultural and market-specific insights.
"""
        
        filename = f"{self.export_folder}/Indian_Tableau_Guide.md"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(guide_content)
        
        # Create Indian market structure JSON
        indian_structure = {
            "project": "Indian PropTech Analytics",
            "market_focus": "Mumbai, Bangalore, Pune",
            "currency": "Indian Rupees (₹)",
            "key_metrics": {
                "price_unit": "Lakhs (₹L)",
                "area_unit": "Square Feet",
                "key_factors": ["Metro Connectivity", "IT Hub Proximity", "Builder Reputation"]
            },
            "dashboards": [
                {
                    "name": "Indian Market Overview",
                    "focus": "Portfolio summary and city comparison",
                    "key_charts": ["City investment scores", "Price distribution", "ROI analysis"]
                },
                {
                    "name": "Mumbai Premium Market",
                    "focus": "Mumbai properties and metro connectivity",
                    "key_charts": ["Metro distance impact", "Locality comparison", "Price trends"]
                },
                {
                    "name": "Bangalore IT Corridors", 
                    "focus": "IT hub proximity and growth potential",
                    "key_charts": ["IT corridor mapping", "Tech company density", "Appreciation trends"]
                },
                {
                    "name": "Pune Emerging Market",
                    "focus": "Infrastructure development and value opportunities",
                    "key_charts": ["Development projects", "Value analysis", "Growth projections"]
                }
            ],
            "data_sources": [
                "indian_properties_investment_data.csv",
                "indian_city_analysis.csv",
                "indian_builder_performance.csv"
            ]
        }
        
        json_filename = f"{self.export_folder}/indian_tableau_structure.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump(indian_structure, f, indent=2)
        
       
