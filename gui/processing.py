import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'outputs')

def ensure_outputs():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    return OUTPUT_DIR

def load_and_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna(subset=['date', 'amount'])
    df['category'] = df['category'].fillna('Uncategorized')
    return df

def summarize(df: pd.DataFrame):
    df['month'] = df['date'].dt.to_period('M').astype(str)
    by_cat = df.groupby('category')['amount'].sum().sort_values()
    by_month = df.groupby('month')['amount'].sum()
    income = df[df['amount'] > 0]['amount'].sum()
    expense = df[df['amount'] < 0]['amount'].sum()
    savings = income + expense
    return by_cat, by_month, income, expense, savings

def plot_charts(df: pd.DataFrame):
    out = ensure_outputs()
    by_cat, by_month, income, expense, savings = summarize(df)

    cat_expenses = by_cat[by_cat < 0].abs()
    plt.figure()
    cat_expenses.plot(kind='bar', title='Spending by Category')
    plt.tight_layout()
    cat_path = os.path.join(out, 'spending_by_category.png')
    plt.savefig(cat_path); plt.close()

    plt.figure()
    by_month.plot(kind='line', marker='o', title='Net by Month')
    plt.tight_layout()
    month_path = os.path.join(out, 'net_by_month.png')
    plt.savefig(month_path); plt.close()

    if cat_expenses.sum() > 0:
        plt.figure()
        cat_expenses.plot(kind='pie', autopct='%1.1f%%', title='Expense Distribution by Category')
        plt.ylabel('')
        plt.tight_layout()
        pie_path = os.path.join(out, 'expense_distribution.png')
        plt.savefig(pie_path); plt.close()
    else:
        pie_path = None

    cleaned_path = os.path.join(out, 'cleaned_expenses.csv')
    df.to_csv(cleaned_path, index=False)

    return {
        'income_total': float(income),
        'expense_total': float(expense),
        'savings_total': float(savings),
        'charts': {'by_category': cat_path, 'by_month': month_path, 'pie': pie_path},
        'cleaned_csv': cleaned_path
    }
