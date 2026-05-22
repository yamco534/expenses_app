import streamlit as st
from utils.data_engine import DataEngine

class UIComponents:
    @staticmethod
    def render_entry_form(user_filter, title):
        with st.container():
            st.subheader("⚡ Quick Entry")
            with st.form(f"form_{user_filter}", clear_on_submit=True):
                # Row 1: Category and Amount
                c1, c2 = st.columns(2)
                with c1:
                    cat_options = ["Eating Out", "Food", "Transport", "Shopping", "Entertainment", "Health", "Bills", "Rent", "Groceries", "Other"]
                    category = st.selectbox("Category", cat_options, key=f"cat_{user_filter}")
                with c2:
                    amount = st.number_input("Amount ($)", min_value=0.0, step=0.01, key=f"amt_{user_filter}")
                
                # Row 2: Description
                description = st.text_input("What was this for?", placeholder="e.g., Weekly groceries", key=f"desc_{user_filter}")
                
                # Submit button with custom styling via CSS (handled in styles.py)
                submit = st.form_submit_button(f"Add to {title}", use_container_width=True)
                
                if submit:
                    # Validation Logic
                    if amount <= 0:
                        st.error("Please enter an amount greater than $0.")
                    elif len(description.strip()) < 3:
                        st.error("Please provide a more descriptive note (min 3 chars).")
                    else:
                        try:
                            # Use Cloud Method
                            DataEngine.add_expense_to_cloud(category, amount, description, user_filter)
                            st.toast(f"✅ Success! ${amount:.2f} synced to Cloud.", icon="☁️")
                            return True
                        except Exception as e:
                            st.error(f"Error syncing to Google Sheets: {e}")
        return False
