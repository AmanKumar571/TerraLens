# indian_excel_generator.py - Excel dashboards for Indian real estate
import pandas as pd
import openpyxl
from openpyxl.chart import BarChart, PieChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.utils import get_column_letter
from database_setup import IndianRealEstateDB
import numpy as np

class IndianExcelDashboardGenerator:
    """Creates Excel dashboards for Indian real estate investment"""
    
    def __init__(self):
        self.db = IndianRealEstateDB()
        self.workbook = None
        
    def create_indian_investment_dashboard(self, filename="Indian_PropTech_Dashboard.xlsx"):
        """Create comprehensive Indian real estate investment dashboard"""
        print("📊 Creating Indian real estate Excel dashboard...")
        
        # Create workbook with multiple sheets
        self.workbook = openpyxl.Workbook()
        
        # Remove default sheet
        self.workbook.remove(self.workbook.active)
        
        # Create Indian market specific sheets
        self._create_indian_summary_sheet()
        self._create_property_analysis_sheet()
        self._create_city_comparison_sheet()
        self._create_investment_recommendations_sheet()
        self._create_market_insights_sheet()
        
        # Save workbook
        self.workbook.save(filename)
        print(f"✅ Indian real estate dashboard created: {filename}")
        
        return filename
    
    def _auto_adjust_column_width(self, ws, max_width=50):
        """Auto-adjust column widths, handling merged cells properly"""
        for col_num in range(1, ws.max_column + 1):
            column_letter = get_column_letter(col_num)
            max_length = 0
            
            for row_num in range(1, ws.max_row + 1):
                try:
                    cell = ws.cell(row=row_num, column=col_num)
                    if cell.value and hasattr(cell, 'value'):
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            
            adjusted_width = min(max_length + 2, max_width)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    def _create_indian_summary_sheet(self):
        """Create executive summary for Indian market"""
        ws = self.workbook.create_sheet("Indian Market Summary")
        
        # Load summary data
        summary_data = self._get_indian_summary_data()
        
        # Title with Indian flag
        ws['A1'] = "🇮🇳 Indian PropTech Analytics - Investment Summary"
        ws['A1'].font = Font(size=18, bold=True, color="FFFFFF")
        ws['A1'].fill = PatternFill(start_color="FF9933", end_color="FF9933", fill_type="solid")
        ws.merge_cells('A1:H1')
        
        # Key metrics section
        ws['A3'] = "Key Investment Metrics"
        ws['A3'].font = Font(size=14, bold=True)
        
        metrics = [
            ["Total Properties Analyzed", summary_data['total_properties']],
            ["Average Investment Score", f"{summary_data['avg_score']:.1f}/100"],
            ["Strong Buy Properties", summary_data['strong_buy']],
            ["Buy Recommendations", summary_data['buy']],
            ["Average Property Price", f"₹{summary_data['avg_price_lakhs']:.1f} Lakhs"],
            ["Expected Average ROI", f"{summary_data['avg_roi']:.1f}%"],
            ["Cities Covered", summary_data['cities_count']],
            ["Premium Locations", "Mumbai, Bangalore, Pune"]
        ]
        
        for i, (metric, value) in enumerate(metrics):
            ws[f'A{i+4}'] = metric
            ws[f'B{i+4}'] = value
            ws[f'A{i+4}'].font = Font(bold=True)
            if "₹" in str(value) or "%" in str(value):
                ws[f'B{i+4}'].font = Font(color="0066CC", bold=True)
        
        # Top Indian investment opportunities
        ws['D3'] = "🏆 Top 5 Indian Investment Opportunities"
        ws['D3'].font = Font(size=14, bold=True)
        
        top_properties = self._get_top_indian_properties(5)
        
        headers = ['Property', 'City/Locality', 'Price (₹L)', 'Score', 'ROI%', 'Recommendation']
        for i, header in enumerate(headers):
            cell = ws[f'{chr(68+i)}{4}']  # D4, E4, F4, G4, H4, I4
            cell.value = header
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="138808", end_color="138808", fill_type="solid")
        
        for i, prop in enumerate(top_properties.itertuples()):
            row = i + 5
            ws[f'D{row}'] = prop.title[:30] + "..." if len(prop.title) > 30 else prop.title
            ws[f'E{row}'] = f"{prop.city}/{prop.locality}"
            ws[f'F{row}'] = f"₹{prop.price/100000:.1f}L"
            ws[f'G{row}'] = f"{prop.total_score:.1f}"
            ws[f'H{row}'] = f"{prop.roi_estimate:.1f}%"
            ws[f'I{row}'] = prop.recommendation
            
            # Color code recommendations
            if prop.recommendation == 'Strong Buy':
                ws[f'I{row}'].fill = PatternFill(start_color="90EE90", end_color="90EE90", fill_type="solid")
            elif prop.recommendation == 'Buy':
                ws[f'I{row}'].fill = PatternFill(start_color="FFFF99", end_color="FFFF99", fill_type="solid")
        
        # Indian market insights
        ws['A13'] = "📈 Indian Market Insights"
        ws['A13'].font = Font(size=14, bold=True)
        
        insights = [
            "• Mumbai: Premium market with excellent metro connectivity",
            "• Bangalore: IT hub with highest growth potential",
            "• Pune: Emerging market with strong infrastructure development",
            "• Metro proximity is the #1 value driver in Indian cities",
            "• IT corridor properties show 15-20% higher appreciation"
        ]
        
        for i, insight in enumerate(insights):
            ws[f'A{14+i}'] = insight
            ws[f'A{14+i}'].font = Font(size=11)
        
        # Auto-adjust column widths using the fixed method
        self._auto_adjust_column_width(ws)
    
    def _create_property_analysis_sheet(self):
        """Create detailed Indian property analysis"""
        ws = self.workbook.create_sheet("Property Analysis")
        
        # Load Indian property data with scores
        property_data = self._get_indian_property_data_with_scores()
        
        if property_data.empty:
            ws['A1'] = "No Indian property data available"
            return
        
        # Headers for Indian market
        headers = ['Property Title', 'City', 'Locality', 'Price (₹L)', 'Carpet Area', 'Price/SqFt', 
                  'BHK', 'Builder', 'Metro Distance', 'IT Hub Proximity', 'Total Score', 
                  'Location Score', 'Value Score', 'Growth Score', 'ROI%', 'Recommendation']
        
        for i, header in enumerate(headers):
            cell = ws.cell(row=1, column=i+1, value=header)
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        
        # Data rows with Indian formatting
        for row_idx, prop in enumerate(property_data.itertuples(), start=2):
            ws.cell(row=row_idx, column=1, value=prop.title)
            ws.cell(row=row_idx, column=2, value=prop.city)
            ws.cell(row=row_idx, column=3, value=prop.locality)
            ws.cell(row=row_idx, column=4, value=f"₹{prop.price/100000:.1f}L")
            ws.cell(row=row_idx, column=5, value=f"{prop.carpet_area:.0f} sqft")
            ws.cell(row=row_idx, column=6, value=f"₹{prop.price_per_sqft:.0f}")
            ws.cell(row=row_idx, column=7, value=prop.bedrooms)
            ws.cell(row=row_idx, column=8, value=prop.builder_name)
            ws.cell(row=row_idx, column=9, value=f"{prop.metro_distance:.1f} km")
            ws.cell(row=row_idx, column=10, value=prop.it_hub_proximity)
            ws.cell(row=row_idx, column=11, value=prop.total_score)
            ws.cell(row=row_idx, column=12, value=prop.location_score)
            ws.cell(row=row_idx, column=13, value=prop.value_score)
            ws.cell(row=row_idx, column=14, value=prop.growth_potential)
            ws.cell(row=row_idx, column=15, value=f"{prop.roi_estimate:.1f}%")
            ws.cell(row=row_idx, column=16, value=prop.recommendation)
        
        # Apply conditional formatting to scores
        score_columns = ['K', 'L', 'M', 'N']  # Total, Location, Value, Growth scores
        for col in score_columns:
            rule = ColorScaleRule(start_type='min', start_color='FF6B6B',
                                mid_type='percentile', mid_value=50, mid_color='FFEB3B',
                                end_type='max', end_color='4CAF50')
            ws.conditional_formatting.add(f'{col}2:{col}{len(property_data)+1}', rule)
        
        # Auto-adjust columns using the fixed method
        self._auto_adjust_column_width(ws, max_width=25)
    
    def _create_city_comparison_sheet(self):
        """Create Indian city comparison analysis"""
        ws = self.workbook.create_sheet("City Comparison")
        
        # Load Indian city data
        city_data = self._get_indian_city_data()
        
        # Title
        ws['A1'] = "🏙️ Indian Cities Investment Comparison"
        ws['A1'].font = Font(size=16, bold=True)
        ws.merge_cells('A1:I1')
        
        # Headers
        headers = ['City', 'Property Count', 'Avg Price (₹L)', 'Avg Score', 'Avg ROI%', 
                  'Best Locality', 'IT Companies', 'Metro Connectivity', 'Recommendation']
        
        for i, header in enumerate(headers):
            cell = ws.cell(row=3, column=i+1, value=header)
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
        
        # Indian city specific data
        indian_cities_info = {
            'Mumbai': {'best_locality': 'Andheri West', 'it_companies': '850+', 'metro': 'Excellent'},
            'Bangalore': {'best_locality': 'Whitefield', 'it_companies': '1200+', 'metro': 'Good'},
            'Pune': {'best_locality': 'Hinjewadi', 'it_companies': '450+', 'metro': 'Fair'}
        }
        
        # Data rows
        for row_idx, city in enumerate(city_data.itertuples(), start=4):
            city_name = city.Index if hasattr(city, 'Index') else str(city[0])
            city_info = indian_cities_info.get(city_name, {'best_locality': 'Central', 'it_companies': '100+', 'metro': 'Fair'})
            
            ws.cell(row=row_idx, column=1, value=city_name)
            ws.cell(row=row_idx, column=2, value=getattr(city, 'property_count', 0))
            ws.cell(row=row_idx, column=3, value=f"₹{getattr(city, 'avg_price_lakhs', 0):.1f}L")
            ws.cell(row=row_idx, column=4, value=f"{getattr(city, 'avg_score', 0):.1f}")
            ws.cell(row=row_idx, column=5, value=f"{getattr(city, 'avg_roi', 0):.1f}%")
            ws.cell(row=row_idx, column=6, value=city_info['best_locality'])
            ws.cell(row=row_idx, column=7, value=city_info['it_companies'])
            ws.cell(row=row_idx, column=8, value=city_info['metro'])
            ws.cell(row=row_idx, column=9, value=getattr(city, 'common_recommendation', 'Consider'))
        
        # Create chart for Indian city comparison
        self._add_indian_city_chart(ws, len(city_data))
        
        # Auto-adjust columns using the fixed method
        self._auto_adjust_column_width(ws, max_width=20)
    
    def _create_investment_recommendations_sheet(self):
        """Create Indian investment recommendations summary"""
        ws = self.workbook.create_sheet("Investment Strategy")
        
        # Title
        ws['A1'] = "💰 Indian Real Estate Investment Strategy"
        ws['A1'].font = Font(size=16, bold=True)
        ws.merge_cells('A1:F1')
        
        # Get recommendation summary
        rec_summary = self._get_indian_recommendation_summary()
        
        # Recommendation breakdown
        ws['A3'] = "📊 Portfolio Recommendation Breakdown"
        ws['A3'].font = Font(size=14, bold=True)
        
        rec_headers = ['Recommendation', 'Properties', 'Percentage', 'Avg Score', 'Avg Price (₹L)', 'Expected ROI%']
        for i, header in enumerate(rec_headers):
            cell = ws.cell(row=4, column=i+1, value=header)
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")
        
        recommendations = ['Strong Buy', 'Buy', 'Consider', 'Hold/Wait', 'Avoid']
        colors = ['90EE90', 'FFFF99', 'FFA500', 'FFB6C1', 'FF6B6B']
        
        for i, rec in enumerate(recommendations):
            if rec in rec_summary.index:
                data = rec_summary.loc[rec]
                row = i + 5
                ws.cell(row=row, column=1, value=rec)
                ws.cell(row=row, column=2, value=data['count'])
                ws.cell(row=row, column=3, value=f"{data['percentage']:.1f}%")
                ws.cell(row=row, column=4, value=f"{data['avg_score']:.1f}")
                ws.cell(row=row, column=5, value=f"₹{data['avg_price']/100000:.1f}L")
                ws.cell(row=row, column=6, value=f"{data['avg_roi']:.1f}%")
                
                # Color code rows
                for col in range(1, 7):
                    ws.cell(row=row, column=col).fill = PatternFill(
                        start_color=colors[i], end_color=colors[i], fill_type="solid"
                    )
        
        # Indian market investment strategy
        ws['A12'] = "🎯 Indian Market Investment Strategy"
        ws['A12'].font = Font(size=14, bold=True)
        
        strategy_text = [
            "1. PRIORITIZE METRO CONNECTIVITY: Properties within 3km of metro stations show 25% higher appreciation",
            "2. TARGET IT CORRIDORS: Bangalore Whitefield, Mumbai Powai, Pune Hinjewadi offer best growth",
            "3. BUILDER REPUTATION MATTERS: Stick to top 10 builders for better resale value",
            "4. 2-3 BHK SWEET SPOT: Highest demand and liquidity in Indian market",
            "5. DIVERSIFY ACROSS CITIES: Balance Mumbai premium with Bangalore growth and Pune value"
        ]
        
        for i, text in enumerate(strategy_text):
            ws[f'A{13+i}'] = text
            ws[f'A{13+i}'].font = Font(size=11)
            ws[f'A{13+i}'].alignment = Alignment(wrap_text=True)
        
        # Auto-adjust columns using the fixed method
        self._auto_adjust_column_width(ws)
    
    def _create_market_insights_sheet(self):
        """Create Indian market insights and trends"""
        ws = self.workbook.create_sheet("Market Insights")
        
        # Title
        ws['A1'] = "📈 Indian Real Estate Market Insights"
        ws['A1'].font = Font(size=16, bold=True)
        ws.merge_cells('A1:G1')
        
        # Market trends
        ws['A3'] = "🔍 Key Market Trends"
        ws['A3'].font = Font(size=14, bold=True)
        
        trends = [
            ["Metro Connectivity Premium", "Properties near metro command 15-25% premium"],
            ["IT Hub Growth", "IT corridor properties appreciate 2-3x faster"],
            ["Builder Brand Value", "Premium builders offer 10-15% better resale"],
            ["Size Preference", "2-3 BHK units have highest demand (65% of market)"],
            ["Price Growth", "Tier-1 cities growing at 8-12% annually"]
        ]
        
        for i, (trend, description) in enumerate(trends):
            ws[f'A{5+i}'] = trend
            ws[f'B{5+i}'] = description
            ws[f'A{5+i}'].font = Font(bold=True, color="0066CC")
        
        # Investment zones
        ws['A12'] = "🎯 Prime Investment Zones"
        ws['A12'].font = Font(size=14, bold=True)
        
        zones = [
            ["Mumbai", "Andheri-Goregaon Corridor", "Metro Line 1 & 7", "₹18,000-₹25,000/sqft"],
            ["Bangalore", "Whitefield-Marathahalli", "IT Capital of India", "₹8,000-₹12,000/sqft"],
            ["Pune", "Hinjewadi-Wakad Belt", "IT Hub + Metro Phase 3", "₹6,000-₹9,000/sqft"]
        ]
        
        zone_headers = ['City', 'Prime Zone', 'Key Factor', 'Price Range']
        for i, header in enumerate(zone_headers):
            cell = ws.cell(row=13, column=i+1, value=header)
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="4CAF50", end_color="4CAF50", fill_type="solid")
        
        for i, zone_data in enumerate(zones):
            for j, data in enumerate(zone_data):
                ws.cell(row=14+i, column=j+1, value=data)
        
        # Auto-adjust columns using the fixed method
        self._auto_adjust_column_width(ws)
    
    def _add_indian_city_chart(self, ws, data_length):
        """Add chart for Indian city comparison"""
        chart = BarChart()
        chart.type = "col"
        chart.style = 10
        chart.title = "Investment Score by Indian City"
        chart.y_axis.title = 'Investment Score'
        chart.x_axis.title = 'Cities'
        
        data = Reference(ws, min_col=4, min_row=3, max_row=3+data_length, max_col=4)
        cats = Reference(ws, min_col=1, min_row=4, max_row=3+data_length)
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(cats)
        
        ws.add_chart(chart, "K3")
    
    # Data loading methods for Indian market
    def _get_indian_summary_data(self):
        """Get summary statistics for Indian dashboard"""
        # Properties summary
        prop_query = "SELECT COUNT(*) as total FROM properties"
        total_properties = pd.read_sql_query(prop_query, self.db.conn)['total'].iloc[0]
        
        # Scores summary
        score_query = '''
        SELECT AVG(total_score) as avg_score,
               AVG(roi_estimate) as avg_roi,
               SUM(CASE WHEN recommendation = 'Strong Buy' THEN 1 ELSE 0 END) as strong_buy,
               SUM(CASE WHEN recommendation = 'Buy' THEN 1 ELSE 0 END) as buy,
               COUNT(DISTINCT p.city) as cities_count
        FROM investment_scores s
        JOIN properties p ON s.property_id = p.id
        '''
        score_data = pd.read_sql_query(score_query, self.db.conn)
        
        # Price summary
        price_query = "SELECT AVG(price) as avg_price FROM properties"
        avg_price = pd.read_sql_query(price_query, self.db.conn)['avg_price'].iloc[0]
        
        return {
            'total_properties': total_properties,
            'avg_score': score_data['avg_score'].iloc[0] or 0,
            'avg_roi': score_data['avg_roi'].iloc[0] or 0,
            'strong_buy': score_data['strong_buy'].iloc[0] or 0,
            'buy': score_data['buy'].iloc[0] or 0,
            'avg_price_lakhs': (avg_price or 0) / 100000,
            'cities_count': score_data['cities_count'].iloc[0] or 0
        }
    
    def _get_top_indian_properties(self, limit=5):
        """Get top-rated Indian properties"""
        query = '''
        SELECT p.title, p.city, p.locality, p.price, s.total_score, s.recommendation, s.roi_estimate
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        ORDER BY s.total_score DESC
        LIMIT ?
        '''
        return pd.read_sql_query(query, self.db.conn, params=[limit])
    
    def _get_indian_property_data_with_scores(self):
        """Get all Indian property data with scores"""
        query = '''
        SELECT p.title, p.city, p.locality, p.price, p.carpet_area, p.price_per_sqft,
               p.bedrooms, p.builder_name, p.metro_distance, p.it_hub_proximity,
               s.total_score, s.location_score, s.value_score, s.growth_potential, 
               s.recommendation, s.roi_estimate
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        ORDER BY s.total_score DESC
        '''
        return pd.read_sql_query(query, self.db.conn)
    
    def _get_indian_city_data(self):
        """Get Indian city comparison data"""
        # First get the basic city statistics
        query = '''
        SELECT p.city,
            COUNT(*) as property_count,
            AVG(p.price)/100000 as avg_price_lakhs,
            AVG(s.total_score) as avg_score,
            AVG(s.roi_estimate) as avg_roi
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        GROUP BY p.city
        ORDER BY avg_score DESC
        '''
        city_data = pd.read_sql_query(query, self.db.conn)
    
        # Get the most common recommendation for each city separately
        rec_query = '''
        SELECT p.city, s.recommendation, COUNT(*) as rec_count
        FROM properties p
        JOIN investment_scores s ON p.id = s.property_id
        GROUP BY p.city, s.recommendation
        '''
        rec_data = pd.read_sql_query(rec_query, self.db.conn)
    
        # Find the most common recommendation for each city
        common_recs = rec_data.loc[rec_data.groupby('city')['rec_count'].idxmax()][['city', 'recommendation']]
        common_recs = common_recs.rename(columns={'recommendation': 'common_recommendation'})
    
        # Merge the data
        city_data = city_data.merge(common_recs, on='city', how='left')
        city_data['common_recommendation'] = city_data['common_recommendation'].fillna('Consider')
    
        return city_data.set_index('city')
    
    def _get_indian_recommendation_summary(self):
        """Get Indian recommendation breakdown"""
        query = '''
        SELECT recommendation,
               COUNT(*) as count,
               AVG(total_score) as avg_score,
               AVG(roi_estimate) as avg_roi,
               AVG(p.price) as avg_price
        FROM investment_scores s
        JOIN properties p ON s.property_id = p.id
        GROUP BY recommendation
        '''
        df = pd.read_sql_query(query, self.db.conn)
        
        if not df.empty:
            total_count = df['count'].sum()
            df['percentage'] = (df['count'] / total_count) * 100
            df = df.set_index('recommendation')
        
        return df
