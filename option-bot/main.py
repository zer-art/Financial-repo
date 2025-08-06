from data_processing import calculate_indicators,find_divergences
from fetch_data import fetch_live_data , symbol , timeframe , num_candles
from model_LR import accuracy_LR ,grid_search
from model_DT import accuracy_dt ,best_dt
from model_RF import accuracy_RF ,model_rf
from model_SVC import accuracy_SVC ,svm_classifier

while True : 
    data = fetch_live_data(symbol=symbol,timeframe=timeframe ,num_candles=num_candles)
    last_row = calculate_indicators(data)
    last_row = find_divergences(last_row)
    last_row = data.iloc[-1][['RSI_Bullish', 'RSI_Bearish',  'MACD_Bullish',
       'MACD_Bearish', 'Stochastic_K_Bullish', 'Stochastic_K_Bearish',
       'StochRSI_Bullish', 'StochRSI_Bearish', 'CCI_Bullish', 'CCI_Bearish',
       'MFI_Bullish', 'MFI_Bearish', 'OBV_Bullish', 'OBV_Bearish',
       'CMF_Bullish', 'CMF_Bearish']].reshape(1,-1)


    if accuracy_SVC > accuracy_dt and accuracy_SVC>accuracy_RF and accuracy_SVC > accuracy_LR  : 
        prediction = svm_classifier.predict(last_row)
        print("SVC model is the best model") 
    elif accuracy_RF > accuracy_dt and accuracy_RF > accuracy_LR and accuracy_RF > accuracy_SVC : 
        prediction = model_rf.predict_proba(last_row)[:, 1]
        print("RF model is the best model") 
    elif accuracy_LR > accuracy_dt and accuracy_LR > accuracy_SVC and accuracy_LR > accuracy_RF : 
        prediction = grid_search.predict(last_row)
        print("LR model is the best model")
    elif accuracy_dt > accuracy_RF and accuracy_dt > accuracy_LR and accuracy_dt > accuracy_SVC :
        prediction = best_dt.predict(last_row)
        print("DT model is the best model")
    else: 
        print("error")    

    print(prediction)