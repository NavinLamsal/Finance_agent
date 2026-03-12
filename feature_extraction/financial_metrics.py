import pandas as pd

class FinancialMetrics:
    @staticmethod
    def calculate_ratios(income, expenses, debt):
        # 1. Net Cashflow
        net_cashflow = income - expenses
        
        # 2. Savings Rate (%)
        savings_rate = (net_cashflow / income * 100) if income > 0 else 0
        
        # 3. Debt-to-Income Ratio
        debt_ratio = (debt / income) if income > 0 else 0
        
        # 4. Burn Rate (Simplified as monthly expenses)
        burn_rate = expenses
        
        return {
            "net_cashflow": round(net_cashflow, 2),
            "savings_rate": f"{round(savings_rate, 2)}%",
            "debt_to_income": round(debt_ratio, 2),
            "burn_rate": round(burn_rate, 2),
            "status": "Stable" if net_cashflow > 0 else "Critical"
        }

    @staticmethod
    def summarize_transactions(df: pd.DataFrame):
        if 'Category' in df.columns and 'Amount' in df.columns:
            return df.groupby('Category')['Amount'].sum().to_dict()
        return {}