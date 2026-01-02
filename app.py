import streamlit as st
import datetime
import pandas as pd
from database.db import init_db, add_transaction, get_transactions
from categories.manager import fetch_all_categories, create_new_category
from analytics.charts import load_data, calculate_total_spent, get_pie_chart

# Page config
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Custom CSS for aesthetics
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        color: white;
        background-color: #4CAF50;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: scale(1.02);
    }
    h1 {
        color: #2c3e50;
        font-family: 'Helvetica Neue', sans-serif;
    }
    h2, h3 {
        color: #34495e;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize DB
init_db()

# Title
st.title("💸 Personal Expense Tracker")

# Sidebar for Navigation
st.sidebar.header("Navigation")
options = ["➕ Add Transaction", "📊 View Statistics", "🏷️ Category Management"]
choice = st.sidebar.radio("Go to", options)

# --- ADD TRANSACTION SECTION ---
if choice == "➕ Add Transaction":
    st.header("📝 Log a New Expense")
    
    with st.form("transaction_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            date = st.date_input("Date", datetime.date.today())
            amount = st.number_input("Amount ($)", min_value=0.01, step=0.01, format="%.2f")
        
        with col2:
            categories = fetch_all_categories()
            category = st.selectbox("Category", categories)
            note = st.text_input("Note (Optional)", placeholder="e.g. Lunch with friends")
        
        submitted = st.form_submit_button("Add Transaction")
        
        if submitted:
            add_transaction(date, amount, category, note)
            st.success(f"✅ Added: {category} - ${amount}")
            st.balloons()

    # Show recent transactions briefly
    st.subheader("Recent Transactions")
    recent = get_transactions()
    if recent:
        df_recent = pd.DataFrame(recent, columns=["Date", "Amount", "Category", "Note"])
        st.dataframe(df_recent.head(), use_container_width=True)

# --- STATISTICS SECTION ---
elif choice == "📊 View Statistics":
    st.header("📈 Analytics Dashboard")
    
    df = load_data()
    
    if df.empty:
        st.info("No transactions found. Add some expenses to see analytics!")
    else:
        # Top level metrics
        total_spent = calculate_total_spent(df)
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>Total Spent</h3>
                <h1 style="color: #e74c3c;">${total_spent:,.2f}</h1>
            </div>
            """, unsafe_allow_html=True)
            
            st.write("### Expense History")
            st.dataframe(df.sort_values(by='date', ascending=False), use_container_width=True)

        with col2:
            st.subheader("Category Distribution")
            fig = get_pie_chart(df)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("No spending data to visualize yet.")

# --- CATEGORY MANAGEMENT SECTION ---
elif choice == "🏷️ Category Management":
    st.header("⚙️ Manage Categories")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Existing Categories")
        current_cats = fetch_all_categories()
        st.write(current_cats)
        
    with col2:
        st.subheader("Add New Category")
        new_cat = st.text_input("Category Name", placeholder="e.g. Subscriptions")
        if st.button("Add Category"):
            if new_cat:
                if create_new_category(new_cat):
                    st.success(f"✅ Category '{new_cat}' added!")
                    st.rerun()
                else:
                    st.error(f"Category '{new_cat}' already exists or invalid.")
            else:
                st.warning("Please enter a category name.")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ by your AI Pair Programmer")
