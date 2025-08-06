import MetaTrader5 as mt5
import pandas as pd
from credentials import login , password , server

# Example usage
symbol = 'EURUSD'
timeframe = '5m'
num_candles = 10000

# Initialize MetaTrader 5
if not mt5.initialize():
    print("MetaTrader5 initialization failed")
    mt5.shutdown()
    exit()

mt5.login(login,password,server)

# Function to fetch live data
def fetch_live_data(symbol='EURUSD', timeframe=mt5.TIMEFRAME_M1, num_candles=500):
    rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, num_candles)
    if rates is None or len(rates) == 0:
        print(f"Failed to fetch data for {symbol}. Check symbol name or connection.")
        return None
    data = pd.DataFrame(rates)
    data['time'] = pd.to_datetime(data['time'], unit='s')
    data.drop(columns='real_volume', inplace=True)
    data.drop(columns='spread', inplace=True)
    data.set_index('time', inplace=True)
    return data
    
data = fetch_live_data(symbol=symbol, timeframe=mt5.TIMEFRAME_M5, num_candles = num_candles)
