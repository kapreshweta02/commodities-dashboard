import pandas as pd
import numpy as np
from scipy.signal import argrelextrema


def trend_detection(data):

    data["MA20"] = data["Close"].rolling(20).mean()
    data["MA50"] = data["Close"].rolling(50).mean()

    if data["MA20"].iloc[-1] > data["MA50"].iloc[-1]:
        return "Bullish"

    elif data["MA20"].iloc[-1] < data["MA50"].iloc[-1]:
        return "Bearish"

    else:
        return "Sideways"


def support_resistance(data):

    lows = data["Low"].values
    highs = data["High"].values

    support_idx = argrelextrema(lows, np.less, order=5)[0]
    resistance_idx = argrelextrema(highs, np.greater, order=5)[0]

    supports = data.iloc[support_idx]["Low"].tail(2)
    resistances = data.iloc[resistance_idx]["High"].tail(2)

    return supports, resistances


def detect_pattern(data):

    highs = data["High"].tail(10)
    lows = data["Low"].tail(10)

    if abs(highs.iloc[-1] - highs.iloc[-3]) < 2:
        return "Double Top Pattern"

    elif abs(lows.iloc[-1] - lows.iloc[-3]) < 2:
        return "Double Bottom Pattern"

    else:
        return "No Major Pattern"
    
def calculate_rsi(data, window=14):

    delta = data["Close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return rsi

def calculate_macd(data):

    exp1 = data["Close"].ewm(span=12, adjust=False).mean()
    exp2 = data["Close"].ewm(span=26, adjust=False).mean()

    macd = exp1 - exp2
    signal = macd.ewm(span=9, adjust=False).mean()

    return macd, signal    