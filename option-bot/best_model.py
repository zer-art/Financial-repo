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
    '''data['Stochastic_K'] = stoch.stoch()
    data['Stochastic_D'] = stoch.stoch_signal()
    stoch_rsi = StochRSIIndicator(data['close'])
    data['StochRSI'] = stoch_rsi.stochrsi_k()
    data['CCI'] = CCIIndicator(data['high'], data['low'], data['close'], window=20).cci()
    data['MFI'] = MFIIndicator(data['high'], data['low'], data['close'], data['tick_volume'], window=14).money_flow_index()'''
    data['OBV'] = OnBalanceVolumeIndicator(data['close'], data['tick_volume']).on_balance_volume()
    '''data['CMF'] = ChaikinMoneyFlowIndicator(data['high'], data['low'], data['close'], data['tick_volume'], window=20).chaikin_money_flow()'''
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
'''data = find_divergences(data)
data = data[['close','open','RSI_Bullish', 'RSI_Bearish', 'MACD_Bullish',
       'MACD_Bearish', 'Stochastic_K_Bullish', 'Stochastic_K_Bearish',
       'StochRSI_Bullish', 'StochRSI_Bearish', 'CCI_Bullish', 'CCI_Bearish',
       'MFI_Bullish', 'MFI_Bearish', 'OBV_Bullish', 'OBV_Bearish',
       'CMF_Bullish', 'CMF_Bearish','EMA','EMA1','EMA2']]'''
data = data.dropna()

data['target'] = (data['close'].shift(-1) > data['close']).replace({True: 1, False: 0})

# Drop the last row since it won't have a next candle
data = data[:-1]


import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
#from data_processing import data
import pandas as pd
import joblib

# Assuming 'data' contains your features and 'target' is your target variable
X = data.drop(columns=['target'])  # Replace 'target' with your actual target column name
y = data['target']  # This should be your target variable

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=1, stratify=y)

# Apply log transformation (if necessary)
X_train_log = np.log1p(X_train)  # log1p handles log(1+x) to avoid log(0)
X_test_log = np.log1p(X_test)

# Initialize and fit the Random Forest model
model_rf = RandomForestClassifier()
model_rf.fit(X_train_log, y_train)

# Get predicted probabilities
probabilities = model_rf.predict_proba(X_test_log)[:, 1]  # Use log-transformed data for probabilities

# Apply a threshold to make predictions
threshold = 0.5  # Start with a default threshold
y_pred_RF = (probabilities >= threshold).astype(int)

# Evaluate the model
accuracy_RF = accuracy_score(y_test, y_pred_RF)
print("Random Forest Model:")
print(f'Overall Accuracy: {accuracy_RF:.2f}')
print(confusion_matrix(y_test, y_pred_RF))

# Calculate confident predictions
confident_threshold = 0.7  # Set your desired confidence threshold
confident_predictions = (probabilities >= confident_threshold).astype(int)

# Calculate accuracy of confident predictions
confident_indices = np.where(confident_predictions == 1)[0]  # Get indices of confident predictions
if len(confident_indices) > 0:
    confident_accuracy = accuracy_score(y_test.iloc[confident_indices], confident_predictions[confident_indices])
    print(f'Accuracy of Confident Predictions: {confident_accuracy:.2f}')
else:
    print("No confident predictions were made.")

# Count confident predictions
num_confident_predictions = len(confident_indices)
print(f'Number of Confident Predictions: {num_confident_predictions}')

feature_imp = pd.Series(
            model_rf.feature_importances_, index=X.columns
        ).sort_values(ascending=False)

print(feature_imp )

# joblib.dump(model_rf, 'random_forest_model.joblib')


'''data = data.drop(columns=['target']) 
last_row = data.iloc[-1]
last_row_data = last_row.to_frame().T

print(model_rf.predict(last_row_data))
print(model_rf.predict_proba(last_row_data))'''