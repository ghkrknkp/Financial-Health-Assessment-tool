import pandas as pd
from datetime import datetime

class FinancialAnalyzer:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df['amount'] = pd.to_numeric(self.df['amount'])
    
    def get_summary(self):
        total_income = self.df[self.df['type'] == 'income']['amount'].sum()
        total_expense = self.df[self.df['type'] == 'expense']['amount'].sum()
        net_profit = total_income - total_expense
        profit_margin = (net_profit / total_income * 100) if total_income > 0 else 0
        
        # Monthly breakdown
        self.df['month'] = self.df['date'].dt.to_period('M')
        monthly = self.df.groupby(['month', 'type'])['amount'].sum().unstack(fill_value=0)
        
        return {
            'total_income': float(total_income),
            'total_expense': float(total_expense),
            'net_profit': float(net_profit),
            'profit_margin': float(profit_margin),
            'monthly_data': monthly.to_dict(),
            'expense_breakdown': self.df[self.df['type'] == 'expense']
                                     .groupby('category')['amount'].sum().to_dict()
        }
    
    def get_insights_prompt(self, summary):
        """Generate prompt for AI analysis"""
        return f"""
Analyze this SME's financial data and provide actionable insights:

Financial Summary:
- Total Income: ₹{summary['total_income']:,.2f}
- Total Expenses: ₹{summary['total_expense']:,.2f}
- Net Profit: ₹{summary['net_profit']:,.2f}
- Profit Margin: {summary['profit_margin']:.2f}%

Expense Breakdown:
{summary['expense_breakdown']}

Provide:
1. Financial Health Score (1-10)
2. Top 3 Strengths
3. Top 3 Risks or Concerns
4. 3 Specific Cost Optimization Recommendations
5. Creditworthiness Assessment (Good/Fair/Poor)

Keep it concise and actionable for a small business owner.
"""
