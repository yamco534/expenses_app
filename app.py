import streamlit as st
import plotly.express as px
import sys
import os

# Add root directory to sys.path to allow imports from utils
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.data_engine import DataEngine
from utils.styles import apply_custom_styles
from utils.components import UIComponents
from expense_manager import add_expense

# --- Configuration & Styling ---
st.set_page_config(page_title="Family Expense Tracker", layout="wide", page_icon="💰")
apply_custom_styles()

st.title("💎 Premium Finance Dashboard")

# --- Data Loading (via DataEngine) ---
df = DataEngine.get_expenses_df()
available_months = DataEngine.get_available_months(df)

# --- Sidebar Filters ---
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/wallet.png", width=60)
    st.title("Control Center")
    selected_month = st.selectbox("📅 Statement Period", available_months)
    st.divider()
    
    with st.expander("📱 Mobile Setup"):
        st.write("To use this as an app:")
        st.write("1. Open in your phone's browser")
        st.write("2. Tap **'Add to Home Screen'**")
    
    st.info("💡 Pro Tip: Select a user tab to add new transactions.")

filtered_df = DataEngine.filter_by_month(df, selected_month)

# --- Navigation Tabs ---
tab_dashboard, tab_yamco, tab_tinoy, tab_shared = st.tabs([
    "📊 Overall Statement", 
    "👤 Yamco's Ledger", 
    "👸 Tinoy's Ledger", 
    "🤝 Household Pool"
])

def render_module(user_filter, title, color_sequence):
    st.header(f"{title} - {selected_month}")
    
    # Filter data via DataEngine
    user_df = DataEngine.filter_by_user(filtered_df, user_filter)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if UIComponents.render_entry_form(user_filter, title):
            st.rerun()

    with col2:
        st.subheader(f"Insights")
        if not user_df.empty:
            tab_dist, tab_comp = st.tabs(["⭕ Distribution", "📊 Comparison"])
            with tab_dist:
                cat_totals = DataEngine.get_totals_by_category(user_df)
                fig_pie = px.pie(cat_totals, values='amount', names='category', 
                             color_discrete_sequence=color_sequence,
                             hole=0.6)
                fig_pie.update_layout(showlegend=True, margin=dict(t=0, b=0, l=0, r=0))
                st.plotly_chart(fig_pie, use_container_width=True)
            with tab_comp:
                comp_df = DataEngine.get_category_comparison(user_df)
                fig_bar = px.bar(comp_df, x='amount', y='category', orientation='h',
                                 color='amount', color_continuous_scale=color_sequence)
                fig_bar.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0))
                st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.info(f"Waiting for data in {selected_month}...")

    st.subheader("Ledger")
    if not user_df.empty:
        st.dataframe(user_df.sort_values('date', ascending=False)[['date', 'category', 'amount', 'description']], use_container_width=True)
    else:
        st.write("No transactions recorded.")

# --- Tab: Dashboard ---
with tab_dashboard:
    st.header(f"Financial Health - {selected_month}")
    if not filtered_df.empty:
        total_spent = filtered_df['amount'].sum()
        st.metric(f"Total Expenditure", f"₪{total_spent:,.2f}")
        
        # Row 1: Key Distributions
        c1, c2 = st.columns(2)
        with c1:
            cat_totals_global = DataEngine.get_totals_by_category(filtered_df)
            fig_global = px.pie(cat_totals_global, values='amount', names='category', 
                                title="Spending Split by Category", hole=0.5,
                                color_discrete_sequence=px.colors.qualitative.Prism)
            fig_global.update_layout(margin=dict(t=40, b=0, l=0, r=0))
            st.plotly_chart(fig_global, use_container_width=True)
        with c2:
            user_totals = DataEngine.get_totals_by_user(filtered_df)
            fig_user = px.pie(user_totals, values='amount', names='user', title="Spending Split by Person", 
                              color_discrete_map={'Yamco':'#1f77b4', 'Tinoy':'#e377c2', 'Shared':'#2ca02c'},
                              hole=0.5)
            fig_user.update_layout(margin=dict(t=40, b=0, l=0, r=0))
            st.plotly_chart(fig_user, use_container_width=True)
            
        st.subheader("📊 Spending Velocity")
        daily_df = DataEngine.get_daily_spending(filtered_df)
        fig_trend = px.area(daily_df, x='date', y='amount', 
                            title="Daily Spending Trend",
                            line_shape='spline',
                            color_discrete_sequence=['#1f77b4'])
        fig_trend.update_layout(xaxis_title="Date", yaxis_title="Amount (₪)", margin=dict(t=40, b=0, l=0, r=0))
        st.plotly_chart(fig_trend, use_container_width=True)

        st.subheader(f"Complete Ledger ({selected_month})")
        st.dataframe(filtered_df.sort_values('date', ascending=False)[['date', 'user', 'category', 'amount', 'description']], use_container_width=True)
    else:
        st.info(f"Insights will appear once you record your first expense for {selected_month}.")

# --- Tab: User Modules ---
with tab_yamco:
    render_module("Yamco", "Yamco Personal", px.colors.sequential.Blues_r)

with tab_tinoy:
    render_module("Tinoy", "Tinoy Personal", px.colors.sequential.RdPu_r)

with tab_shared:
    render_module("Shared", "Shared Household", px.colors.sequential.Greens_r)
