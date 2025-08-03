import yfinance as yf
def get_stock_price(ticker):
    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="1d")
        if history.empty:
            print(f"{ticker}: No data found or symbol may be delisted.")
            return ticker, None
        price = history["Close"].iloc[-1]
        return ticker, price
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return ticker, None
ticker_list = ["20MICRONS.NS", "TRITURBINE.NS", "UBL.NS"]
for ticker in ticker_list:
    print(get_stock_price(ticker))
