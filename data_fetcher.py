import yfinance as yf

def get_data(symbol, period):

    data = yf.download(symbol, period=period, interval="1d")

    data.columns = data.columns.get_level_values(0)

    data = data.dropna()

    return data