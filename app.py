import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set page config
st.set_page_config(page_title="Trader Behavior Dashboard", layout="wide")

st.title("📈 Trader Behavior & Market Sentiment Dashboard")
st.markdown("Explore how Bitcoin Fear & Greed index impacts trader performance on Hyperliquid.")

# Load the processed data from analysis.py
@st.cache_data
def load_data():
    try:
        return pd.read_csv('processed_dashboard_data.csv')
    except FileNotFoundError:
        st.error("Please run analysis.py first to generate the processed data.")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    # Sidebar for filtering
    st.sidebar.header("Dashboard Filters")
    sentiment_filter = st.sidebar.selectbox("Select Market Sentiment", ["All", "Greed", "Fear"])
    
    # Apply filter
    filtered_df = df if sentiment_filter == "All" else df[df['classification'].str.capitalize() == sentiment_filter]
    
    # Top Level Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Trades Analyzed", f"{filtered_df['trades_per_day'].sum():,}")
    col2.metric("Average Win Rate", f"{filtered_df['win_rate'].mean() * 100:.2f}%")
    col3.metric("Average Trade Size", f"${filtered_df['avg_trade_size'].mean():,.2f}")
    
    st.divider()
    
    # Layout with two columns for charts
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.subheader("Daily PnL Distribution by Sentiment")
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.boxplot(x='classification', y='daily_pnl', data=df, ax=ax, palette='Set2')
        st.pyplot(fig)
        
    with col_chart2:
        st.subheader("Trade Volume vs Win Rate")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        sns.scatterplot(x='win_rate', y='avg_trade_size', hue='classification', data=filtered_df, ax=ax2, alpha=0.6)
        st.pyplot(fig2)

    st.markdown("""
    **Key Insights:**
    * Leverage and trade frequency heavily shift based on sentiment regimes.
    * K-Means clustering (see repository) reveals distinct 'Whale' and 'Sniper' archetypes responding differently to Fear days.
    """)