# run_scoring.py - Execute investment scoring
from indian_scoring_engine import IndianInvestmentScoringEngine
from indian_portfolio_analyzer import IndianPortfolioAnalyzer

def main():
    """Run Indian investment scoring and analysis"""
    
    print("🔄 Starting Indian investment scoring pipeline...")
    
    # Calculate investment scores
    scoring_engine = IndianInvestmentScoringEngine()
    scored_data = scoring_engine.calculate_all_scores()
    
    if scored_data is not None:
        # Generate portfolio analysis
        analyzer = IndianPortfolioAnalyzer()
        report = analyzer.generate_indian_investment_report()
        
        # Display top recommendations
        top_investments = scoring_engine.get_top_indian_investments(5)
        
        print("\n🏆 Top 5 Indian Investment Opportunities:")
        for idx, prop in top_investments.iterrows():
            price_lakhs = prop['price'] / 100000
            print(f"{idx+1}. {prop['title']}")
            print(f"   Location: {prop['locality']}, {prop['city']}")
            print(f"   Score: {prop['total_score']:.1f} | {prop['recommendation']}")
            print(f"   Price: ₹{price_lakhs:.1f}L | ROI: {prop['roi_estimate']:.1f}%")
            print(f"   Area: {prop['carpet_area']:.0f} sqft")
            print()
        
        print("✅ Indian investment scoring complete!")
        print(f"📊 Portfolio Summary:")
        print(f"   Strong Buy: {report['strong_buy']} properties")
        print(f"   Buy: {report['buy']} properties") 
        print(f"   Average Score: {report['avg_score']:.1f}/100")
        print(f"   Expected ROI: {report['avg_roi']:.1f}%")
       
        
        return report
    else:
        print("❌ No data available for scoring. Run previous phases first.")
        return None

if __name__ == "__main__":
    main()