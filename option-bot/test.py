import MetaTrader5 as mt5
import pandas as pd
import numpy as np
from ta.trend import EMAIndicator, MACD, ADXIndicator, CCIIndicator
from ta.momentum import RSIIndicator, StochasticOscillator
from ta.volume import OnBalanceVolumeIndicator, AccDistIndexIndicator
from ta.volatility import BollingerBands, AverageTrueRange


# Initialize MT5 connection
if not mt5.initialize():
    print("Failed to initialize MetaTrader5")
    quit()

# Function to fetch OHLC data
def fetch_ohlc(symbol, timeframe, n_bars):
    rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, n_bars)
    df = pd.DataFrame(rates)
    df['time'] = pd.to_datetime(df['time'], unit='s')
    df['candle'] = np.where(df['close'] >= df['open'], 1, 0)
    df['last_candle'] = df['candle'].shift(1)
    df['second_last_candle'] = df['candle'].shift(2)
    df.set_index('time', inplace=True)
    df = df.drop(columns=['real_volume', 'spread'])
    df['target'] = (df['close'].shift(-1) > df['close']).replace({True: 1, False: 0})
    df = df.dropna()
    return df

data = fetch_ohlc(symbol='EURUSD'  ,timeframe= mt5.TIMEFRAME_M1 , n_bars= 10000)
print(data.head())