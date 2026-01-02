import pandas as pd
import plotly.express as px
from database.db import get_connection

def load_data():
    """Loads transaction data into a Pandas DataFrame."""
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()
    return df

def calculate_total_spent(df):
    """Calculates total amount spent."""
    if df.empty:
        return 0.0
    return df['amount'].sum()

def get_pie_chart(df):
    """Generates a Plotly pie chart for category-wise distribution, excluding zero values."""
    if df.empty:
        return None

    # Group by category and sum amounts
    category_stats = df.groupby('category')['amount'].sum().reset_index()
    
    # Filter out categories with 0 or negative spending (though spending usually positive)
    filtered_stats = category_stats[category_stats['amount'] > 0]
    
    if filtered_stats.empty:
        return None

    fig = px.pie(
        filtered_stats, 
        values='amount', 
        names='category', 
        title='Expense Distribution',
        hole=0.4, # Donut chart style for better look
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(transition_duration=500)
    
    return fig
