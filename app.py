import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Trader Behavior Dashboard", layout="wide")

st.title("📈 Trader Behavior vs Market Sentiment Dashboard")

st.markdown(
"""
This dashboard explores how **market sentiment (Fear / Greed)** affects  
**trader performance and behavior**.
"""
)

# Sidebar
mode = st.sidebar.radio(
    "Select Mode",
    ["Upload Dataset", "Manual Simulation"]
)

# =========================
# MODE 1: DATASET ANALYSIS
# =========================

if mode == "Upload Dataset":

    st.sidebar.header("Upload Files")

    sentiment_file = st.sidebar.file_uploader(
        "Upload Fear & Greed Dataset", type=["csv"]
    )

    trader_file = st.sidebar.file_uploader(
        "Upload Trader Dataset", type=["csv"]
    )

    if sentiment_file and trader_file:

        df_fear_greed_index = pd.read_csv(sentiment_file)
        df_historical_data = pd.read_csv(trader_file)

        # preprocessing
        df_fear_greed_index["date"] = pd.to_datetime(df_fear_greed_index["date"])
        df_historical_data["Timestamp IST"] = pd.to_datetime(
            df_historical_data["Timestamp IST"],
            dayfirst=True
        )

        df_historical_data["date"] = df_historical_data["Timestamp IST"].dt.date
        df_fear_greed_index["date"] = df_fear_greed_index["date"].dt.date

        df = df_historical_data.merge(
            df_fear_greed_index[["date", "classification"]],
            on="date",
            how="left"
        )

        # KPI metrics
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Trades", len(df))
        col2.metric("Total Traders", df["Account"].nunique())
        col3.metric("Total PnL", round(df["Closed PnL"].sum(), 2))
        col4.metric("Avg Trade Size", round(df["Size USD"].mean(), 2))

        st.divider()

        # Sentiment filter
        sentiment = st.selectbox(
            "Filter by Sentiment",
            ["All"] + list(df["classification"].dropna().unique())
        )

        if sentiment != "All":
            df = df[df["classification"] == sentiment]

        # PnL distribution
        fig = px.box(
            df,
            x="classification",
            y="Closed PnL",
            color="classification",
            title="Profit Distribution by Sentiment"
        )

        st.plotly_chart(fig, use_container_width=True)

        # Trades over time
        trades = df.groupby("date").size().reset_index(name="trades")

        fig2 = px.line(
            trades,
            x="date",
            y="trades",
            title="Trading Activity Over Time"
        )

        st.plotly_chart(fig2, use_container_width=True)

        # Long vs Short
        side = df["Side"].value_counts().reset_index()
        side.columns = ["Side", "Count"]

        fig3 = px.pie(
            side,
            values="Count",
            names="Side",
            title="Long vs Short Trades"
        )

        st.plotly_chart(fig3, use_container_width=True)

    else:
        st.info("Upload both datasets to start analysis.")

# =========================
# MODE 2: MANUAL SIMULATION
# =========================

else:

    st.subheader("Manual Trader Simulation")

    col1, col2, col3 = st.columns(3)

    with col1:
        sentiment = st.selectbox(
            "Market Sentiment",
            ["Fear", "Greed", "Extreme Fear", "Extreme Greed"]
        )

    with col2:
        trade_size = st.number_input(
            "Trade Size (USD)",
            min_value=1,
            value=1000
        )

    with col3:
        pnl = st.number_input(
            "Trade Profit / Loss",
            value=50
        )

    trades = st.slider(
        "Number of Trades",
        1,
        100,
        10
    )

    # Generate simulated data
    sim_df = pd.DataFrame({
        "classification": [sentiment]*trades,
        "Size USD": np.random.normal(trade_size, trade_size*0.2, trades),
        "Closed PnL": np.random.normal(pnl, abs(pnl)*0.5+1, trades)
    })

    st.divider()

    st.subheader("Simulated Trading Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Trades", trades)
    col2.metric("Avg Trade Size", round(sim_df["Size USD"].mean(),2))
    col3.metric("Total PnL", round(sim_df["Closed PnL"].sum(),2))

    fig = px.scatter(
        sim_df,
        x="Size USD",
        y="Closed PnL",
        color="classification",
        title="Trade Size vs Profit"
    )

    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.histogram(
        sim_df,
        x="Closed PnL",
        title="Profit Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)