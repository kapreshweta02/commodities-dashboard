import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from scipy.signal import argrelextrema
import datetime

# --------------------------
# Page Configuration
# --------------------------

st.set_page_config(
    page_title="Commodities Market Dashboard",
    layout="wide"
)

# --------------------------
# Dark Theme Style
# --------------------------

st.markdown("""
<style>
body {
    background-color: #0E1117;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("Commodities Market Intelligence Dashboard")

# --------------------------
# Market Status
# --------------------------

now = datetime.datetime.now()

market_status = "Closed"

if 9 <= now.hour <= 17:
    market_status = "Live"

st.info(f"Market Status: {market_status} | Last Updated: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# --------------------------
# Sidebar Controls
# --------------------------

st.sidebar.header("Market Controls")

commodities = {
    "Gold": "GC=F",
    "Silver": "SI=F",
    "Crude Oil": "CL=F",
    "Natural Gas": "NG=F",
    "Copper": "HG=F"
}

asset = st.sidebar.selectbox(
    "Select Commodity",
    list(commodities.keys())
)

timeframes = {
    "1 Week": "7d",
    "1 Month": "1mo",
    "3 Months": "3mo",
    "6 Months": "6mo"
}

period = st.sidebar.selectbox(
    "Select Timeframe",
    list(timeframes.keys())
)

symbol = commodities[asset]

# --------------------------
# Fetch Data
# --------------------------

data = yf.download(symbol, period=timeframes[period], interval="1d")

data.columns = data.columns.get_level_values(0)

data = data.dropna()

# --------------------------
# Moving Averages
# --------------------------

data["MA20"] = data["Close"].rolling(20).mean()
data["MA50"] = data["Close"].rolling(50).mean()

price = data["Close"].iloc[-1]

# --------------------------
# Price Change
# --------------------------

price_change = data["Close"].iloc[-1] - data["Close"].iloc[-2]
price_change_pct = (price_change / data["Close"].iloc[-2]) * 100

# --------------------------
# Trend Detection
# --------------------------

if data["MA20"].iloc[-1] > data["MA50"].iloc[-1]:
    trend = "Bullish"
elif data["MA20"].iloc[-1] < data["MA50"].iloc[-1]:
    trend = "Bearish"
else:
    trend = "Sideways"

# --------------------------
# Pattern Detection
# --------------------------

highs = data["High"].tail(10)
lows = data["Low"].tail(10)

if abs(highs.iloc[-1] - highs.iloc[-3]) < 2:
    pattern = "Double Top Pattern"
elif abs(lows.iloc[-1] - lows.iloc[-3]) < 2:
    pattern = "Double Bottom Pattern"
else:
    pattern = "No Major Pattern"

# --------------------------
# Support & Resistance
# --------------------------

lows_all = data["Low"].values
highs_all = data["High"].values

support_idx = argrelextrema(lows_all, np.less, order=5)[0]
resistance_idx = argrelextrema(highs_all, np.greater, order=5)[0]

supports = data.iloc[support_idx]["Low"].tail(2)
resistances = data.iloc[resistance_idx]["High"].tail(2)

# --------------------------
# RSI Calculation
# --------------------------

delta = data["Close"].diff()

gain = delta.where(delta > 0, 0)
loss = -delta.where(delta < 0, 0)

avg_gain = gain.rolling(14).mean()
avg_loss = loss.rolling(14).mean()

rs = avg_gain / avg_loss

rsi = 100 - (100 / (1 + rs))

# --------------------------
# MACD Calculation
# --------------------------

exp1 = data["Close"].ewm(span=12, adjust=False).mean()
exp2 = data["Close"].ewm(span=26, adjust=False).mean()

macd = exp1 - exp2
signal = macd.ewm(span=9, adjust=False).mean()

# --------------------------
# AI Analyst Generator
# --------------------------

def generate_ai_analysis(asset, price, trend, pattern, supports, resistances):

    text = f"""
### AI Market Analyst Report

The commodity **{asset}** is currently trading at **{round(price,2)}**.

Based on moving average signals, the market trend appears **{trend}**.

Pattern analysis indicates **{pattern}** forming in recent sessions.

Key Support Levels:
{supports.values}

Key Resistance Levels:
{resistances.values}

Seasonality Insight:
Commodity markets are heavily influenced by macroeconomic factors such as inflation expectations, global supply-demand dynamics, and currency movements like USD strength.

Energy commodities often react to geopolitical developments while precious metals typically strengthen during economic uncertainty.

Traders closely monitor these levels to identify breakout or reversal opportunities.
"""

    return text


# --------------------------
# Top Dashboard Metrics
# --------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric("Commodity", asset)

col2.metric(
    "Current Price",
    f"${round(price,2)}",
    f"{round(price_change_pct,2)}%"
)

col3.metric("Trend", trend)

col4.metric("Pattern", pattern)

# --------------------------
# Trend Badge
# --------------------------

if trend == "Bullish":
    st.success("Market Trend: Bullish 📈")
elif trend == "Bearish":
    st.error("Market Trend: Bearish 📉")
else:
    st.warning("Market Trend: Sideways ➖")

# --------------------------
# Tabs Layout
# --------------------------

tab1, tab2, tab3 = st.tabs([
    "Price Chart",
    "Technical Indicators",
    "Market Analysis"
])

# --------------------------
# Price Chart
# --------------------------

with tab1:

    # Mini Trend Chart
    trend_fig = go.Figure()

    trend_fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["Close"],
            mode="lines",
            line=dict(color="cyan"),
            name="Price Trend"
        )
    )

    trend_fig.update_layout(
        title="Short-Term Price Trend",
        height=250
    )

    st.plotly_chart(trend_fig, use_container_width=True)

    fig = go.Figure()

    fig.add_trace(
        go.Candlestick(
            x=data.index,
            open=data["Open"],
            high=data["High"],
            low=data["Low"],
            close=data["Close"],
            name="Price"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MA20"],
            name="MA20"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MA50"],
            name="MA50"
        )
    )

    for s in supports:
        fig.add_hline(y=s, line_dash="dash")

    for r in resistances:
        fig.add_hline(y=r, line_dash="dash")

    fig.add_annotation(
        x=data.index[-1],
        y=data["High"].max(),
        text=f"Pattern Detected: {pattern}",
        showarrow=True,
        arrowhead=2
    )

    fig.update_layout(
        title=f"{asset} Price Chart",
        height=600
    )

    st.plotly_chart(fig, use_container_width=True)

    volume_fig = go.Figure()

    volume_fig.add_trace(
        go.Bar(
            x=data.index,
            y=data["Volume"],
            name="Volume"
        )
    )

    volume_fig.update_layout(
        title="Trading Volume",
        height=250
    )

    st.plotly_chart(volume_fig, use_container_width=True)

# --------------------------
# Indicators
# --------------------------

with tab2:

    rsi_fig = go.Figure()

    rsi_fig.add_trace(
        go.Scatter(
            x=data.index,
            y=rsi,
            name="RSI"
        )
    )

    rsi_fig.add_hline(y=70, line_dash="dash")
    rsi_fig.add_hline(y=30, line_dash="dash")

    rsi_fig.update_layout(
        title="RSI Indicator",
        yaxis=dict(range=[0,100]),
        height=300
    )

    st.plotly_chart(rsi_fig, use_container_width=True)

    macd_fig = go.Figure()

    macd_fig.add_trace(
        go.Scatter(
            x=data.index,
            y=macd,
            name="MACD"
        )
    )

    macd_fig.add_trace(
        go.Scatter(
            x=data.index,
            y=signal,
            name="Signal Line"
        )
    )

    macd_fig.update_layout(
        title="MACD Indicator",
        height=300
    )

    st.plotly_chart(macd_fig, use_container_width=True)

# --------------------------
# Market Analysis
# --------------------------

with tab3:

    analysis_text = generate_ai_analysis(
        asset,
        price,
        trend,
        pattern,
        supports,
        resistances
    )

    st.markdown(analysis_text)