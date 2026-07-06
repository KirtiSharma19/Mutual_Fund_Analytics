import os
import pandas as pd

def recommend_funds(risk_appetite):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    master = pd.read_csv(os.path.join(base_dir, 'data', 'raw', '01_fund_master.csv'))
    scorecard = pd.read_csv(os.path.join(base_dir, 'data', 'processed', 'fund_scorecard.csv'))
    #merging datasets
    merged = pd.merge(scorecard, master[['amfi_code', 'risk_category']], on='amfi_code')
    
    risk_map = {
        'Low': ['Low', 'Low to Moderate'],
        'Moderate': ['Moderate', 'Moderately High'],
        'High': ['High', 'Very High']
    }
    
    target_categories = risk_map.get(risk_appetite, ['Moderate'])
    filtered_funds = merged[merged['risk_category'].isin(target_categories)]
    
    # Extract top 3 candidates sorted explicitly by historical Sharpe values
    top_3 = filtered_funds.sort_values(by='sharpe_ratio', ascending=False).head(3)
    
    return top_3[['scheme_name', 'sharpe_ratio', 'risk_category', 'composite_score']]

if __name__ == '__main__':
    # Test client simulation
    print("--- Personal Fund Advisor System Engine ---")
    user_appetite = input("Enter your risk tolerance profile (Low / Moderate / High): ").strip()
    
    try:
        suggestions = recommend_funds(user_appetite)
        print(f"\nTop 3 Recommended Funds for a '{user_appetite}' Profile:")
        print(suggestions.to_string(index=False))
    except Exception as err:
        print("Error compiling targeted fund matches. Validate entry parameters.", err)