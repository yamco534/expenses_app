import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime

# --- IMPORTANT: Cloud Configuration ---
# To make this work locally, you must create a folder '.streamlit' 
# and a file 'secrets.toml' with your Google Sheet URL.
# On Streamlit Cloud, you will paste these into the 'Secrets' dashboard.

class DataEngine:
    @staticmethod
    def get_connection():
        # Using the direct URL from secrets to ensure connection stability
        return st.connection("gsheets", type=GSheetsConnection)

    @staticmethod
    def get_expenses_df():
        conn = DataEngine.get_connection()
        try:
            # We explicitly pass the URL from secrets here to avoid "Spreadsheet not specified" error
            df = conn.read(
                spreadsheet=st.secrets["gsheets"]["spreadsheet"],
                ttl=0
            )
            
            if df.empty:
                return pd.DataFrame(columns=["id", "date", "category", "amount", "description", "expense_type", "user"])
            
            df['date'] = pd.to_datetime(df['date'])
            df['month_year'] = df['date'].dt.strftime('%B %Y')
            return df
        except Exception as e:
            st.error(f"Error connecting to Google Sheets: {e}")
            return pd.DataFrame(columns=["id", "date", "category", "amount", "description", "expense_type", "user"])

    @staticmethod
    def get_available_months(df):
        if df.empty:
            return [pd.Timestamp.now().strftime('%B %Y')]
        return sorted(df['month_year'].unique(), reverse=True)

    @staticmethod
    def filter_by_month(df, month_year):
        if df.empty:
            return df
        return df[df['month_year'] == month_year]

    @staticmethod
    def filter_by_user(df, user):
        if df.empty:
            return df
        return df[df['user'] == user]

    @staticmethod
    def get_totals_by_category(df):
        if df.empty:
            return pd.DataFrame(columns=['category', 'amount'])
        return df.groupby('category')['amount'].sum().reset_index()

    @staticmethod
    def get_totals_by_user(df):
        if df.empty:
            return pd.DataFrame(columns=['user', 'amount'])
        return df.groupby('user')['amount'].sum().reset_index()

    @staticmethod
    def get_daily_spending(df):
        if df.empty:
            return pd.DataFrame(columns=['date', 'amount'])
        return df.groupby('date')['amount'].sum().reset_index().sort_values('date')

    @staticmethod
    def get_category_comparison(df):
        if df.empty:
            return pd.DataFrame(columns=['category', 'amount'])
        return df.groupby('category')['amount'].sum().sort_values(ascending=True).reset_index()

    @staticmethod
    def add_expense_to_cloud(category, amount, description, user, expense_type="General"):
        conn = DataEngine.get_connection()
        
        # Read current data to get next ID
        df = conn.read(ttl=0)
        next_id = 1
        if not df.empty:
            next_id = int(df['id'].max()) + 1
        
        new_row = pd.DataFrame([{
            "id": next_id,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "category": category,
            "amount": float(amount),
            "description": description,
            "expense_type": expense_type,
            "user": user
        }])
        
        # Combine and update the cloud sheet
        updated_df = pd.concat([df, new_row], ignore_index=True)
        conn.update(data=updated_df)
        return True
