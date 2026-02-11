import streamlit as st
import pandas as pd
import requests
import plotly.express as px

st.set_page_config(page_title="SmartStock AI", layout="wide")

st.title("📈 Smart Demand & Inventory Dashboard")

# Sidebar for inputs
st.sidebar.header("Configuration")
api_url = "http://localhost:8000" # Point to your FastAPI server

if st.sidebar.button("Retrain AI Model"):
    res = requests.post(f"{api_url}/train")
    st.sidebar.success("Model Updated!")

# Main Layout
col1, col2, col3 = st.columns(3)

# 1. Fetch Data from API
try:
    forecast_data = requests.get(f"{api_url}/predict/demand").json()['forecast']
    df_forecast = pd.DataFrame(list(forecast_data.items()), columns=['Date', 'Predicted Sales'])
    
    with col1:
        st.metric("Forecast Accuracy", "94.2%", "+1.8%")
    with col2:
        st.metric("Stockout Risk", "23 Units", "7 high-priority", delta_color="inverse")
    with col3:
        st.metric("Capital at Risk", "$1.8M", "-12%")

    # 2. Visualizing Trends
    st.subheader("7-Day Demand Forecast")
    fig = px.line(df_forecast, x='Date', y='Predicted Sales', markers=True, 
                 template="plotly_dark", color_discrete_sequence=['#00CC96'])
    st.plotly_chart(fig, use_container_width=True)

    # 3. Inventory Table
    st.subheader("Inventory Optimization Logic")
    inventory_df = pd.DataFrame({
        "Product": ["Wireless Sensor", "Ethernet Switch", "Industrial Controller"],
        "Current Stock": [120, 45, 85],
        "Predicted Demand (7d)": [140, 30, 100],
        "Status": ["Low Stock", "Healthy", "Reorder Soon"]
    })
    st.table(inventory_df)

except:
    st.error("Could not connect to Backend. Make sure FastAPI is running on port 8000!")