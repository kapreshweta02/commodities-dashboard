# Commodities Market Intelligence Dashboard

## Overview
This project is an interactive commodities market analysis dashboard built using Streamlit.
It allows users to analyze real-time commodity price data with technical indicators, trend analysis, chart pattern detection, and support/resistance levels.

The dashboard fetches live market data from Yahoo Finance API and provides an intuitive interface for exploring commodity price movements.

## Supported Commodities
The dashboard includes five commodity assets:

* Gold
* Silver
* Crude Oil
* Natural Gas
* Copper

These assets were selected to represent different commodity sectors including precious metals, energy, and industrial metals.

## Features

### Real-Time Market Data

The application fetches live market data using the Yahoo Finance API (yfinance).
No static datasets or pre-downloaded files are used.

### Interactive Price Charts

* Candlestick price chart
* Trading volume chart
* Selectable timeframes:

  * 1 Week
  * 1 Month
  * 3 Months
  * 6 Months

### Trend Analysis

The application determines the market trend using moving averages:

* MA20
* MA50

Trend classification:

* Bullish
* Bearish
* Sideways

### Chart Pattern Detection

The system detects basic chart patterns including:

* Double Top
* Double Bottom

Detected patterns are visually annotated on the price chart.

### Support and Resistance Levels

Support and resistance levels are calculated programmatically using local minima and maxima detection.

The dashboard displays:

* Minimum 2 support levels
* Minimum 2 resistance levels

These levels are plotted directly on the chart.

### Technical Indicators

The dashboard includes the following indicators:

* RSI (Relative Strength Index)
* MACD (Moving Average Convergence Divergence)

### Market Analysis Panel

A dynamic analysis panel explains the current market situation including:

* Current price
* Trend direction
* Detected pattern
* Support levels
* Resistance levels

## Technology Stack

* Python
* Streamlit
* Plotly
* Pandas
* NumPy
* SciPy
* yfinance

## Project Structure

commodities-market-dashboard

app.py
requirements.txt
README.md

## Running the Project Locally

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

The dashboard will open in your browser.

## Live Deployment

Live Dashboard URL:
(Add your Streamlit deployment link here)

## Author
Shweta Kapre
