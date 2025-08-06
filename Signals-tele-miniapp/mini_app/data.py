import yfinance as yf

def fetch_nifty_banknifty_data():
    """
    Fetch live Nifty and Bank Nifty data using yfinance.
    
    Returns:
        dict: A dictionary containing the latest data for Nifty and Bank Nifty.
    """
    try:
        nifty = yf.Ticker("^NSEI")
        bank_nifty = yf.Ticker("^NSEBANK")
        
        nifty_data = nifty.history(period="1d")
        bank_nifty_data = bank_nifty.history(period="1d")
        
        return {
            "nifty": {
                "current_price": nifty_data['Close'].iloc[-1],
                "open": nifty_data['Open'].iloc[-1],
                "high": nifty_data['High'].iloc[-1],
                "low": nifty_data['Low'].iloc[-1],
                "volume": nifty_data['Volume'].iloc[-1],
            },
            "bank_nifty": {
                "current_price": bank_nifty_data['Close'].iloc[-1],
                "open": bank_nifty_data['Open'].iloc[-1],
                "high": bank_nifty_data['High'].iloc[-1],
                "low": bank_nifty_data['Low'].iloc[-1],
                "volume": bank_nifty_data['Volume'].iloc[-1],
            }
        }
    except Exception as e:
        return {"error": str(e)}
