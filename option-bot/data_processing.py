from fetch_data import data 
from ta.momentum import RSIIndicator, StochasticOscillator, StochRSIIndicator
from ta.trend import MACD, CCIIndicator
from ta.volume import MFIIndicator, OnBalanceVolumeIndicator, ChaikinMoneyFlowIndicator
import pandas as pd

# Function to calculate indicators
def calculate_indicators(data):
    data['RSI'] = RSIIndicator(data['close'], window=14).rsi()
    macd = MACD(data['close'])
    data['MACD'] = macd.macd()
    data['Signal_Line'] = macd.macd_signal()
    stoch = StochasticOscillator(data['high'], data['low'], data['close'])
    data['Stochastic_K'] = stoch.stoch()
    data['Stochastic_D'] = stoch.stoch_signal()
    stoch_rsi = StochRSIIndicator(data['close'])
    data['StochRSI'] = stoch_rsi.stochrsi_k()
    data['CCI'] = CCIIndicator(data['high'], data['low'], data['close'], window=20).cci()
    data['MFI'] = MFIIndicator(data['high'], data['low'], data['close'], data['tick_volume'], window=14).money_flow_index()
    data['OBV'] = OnBalanceVolumeIndicator(data['close'], data['tick_volume']).on_balance_volume()
    data['CMF'] = ChaikinMoneyFlowIndicator(data['high'], data['low'], data['close'], data['tick_volume'], window=20).chaikin_money_flow()
    data['EMA'] = data['close'].ewm(span=21, adjust=False).mean()
    data['EMA1'] = data['close'].ewm(span=50, adjust=False).mean()
    data['EMA2'] = data['close'].ewm(span=200, adjust=False).mean()


    return data

# Function to find divergences
def find_divergences(data):
    def detect_divergence(price_column, indicator_column):
        price_high = (data[price_column].shift(1) < data[price_column]) & (data[price_column].shift(-1) < data[price_column])
        price_low = (data[price_column].shift(1) > data[price_column]) & (data[price_column].shift(-1) > data[price_column])
        ind_high = (data[indicator_column].shift(1) < data[indicator_column]) & (data[indicator_column].shift(-1) < data[indicator_column])
        ind_low = (data[indicator_column].shift(1) > data[indicator_column]) & (data[indicator_column].shift(-1) > data[indicator_column])
        bullish_divergence = price_low & ind_low
        bearish_divergence = price_high & ind_high
        return bullish_divergence, bearish_divergence

    indicators = ['RSI', 'MACD', 'Stochastic_K', 'StochRSI', 'CCI', 'MFI', 'OBV', 'CMF']
    for indicator in indicators:
        data[f'{indicator}_Bullish'], data[f'{indicator}_Bearish'] = detect_divergence('close', indicator)
    return data


# Model Training Data 

data= calculate_indicators(data)
data = find_divergences(data)
data = data[['close','open','RSI_Bullish', 'RSI_Bearish', 'MACD_Bullish',
       'MACD_Bearish', 'Stochastic_K_Bullish', 'Stochastic_K_Bearish',
       'StochRSI_Bullish', 'StochRSI_Bearish', 'CCI_Bullish', 'CCI_Bearish',
       'MFI_Bullish', 'MFI_Bearish', 'OBV_Bullish', 'OBV_Bearish',
       'CMF_Bullish', 'CMF_Bearish','EMA','EMA1','EMA2']]
data = data.dropna()

data['target'] = (data['close'].shift(-1) > data['close']).replace({True: 1, False: 0})

# Drop the last row since it won't have a next candle
data = data[:-1]
