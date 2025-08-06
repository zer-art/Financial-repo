import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from data_processing import data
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

joblib.dump(model_rf, 'random_forest_model.joblib')


data = data.drop(columns=['target']) 
last_row = data.iloc[-1]
last_row_data = last_row.to_frame().T

print(model_rf.predict(last_row_data))
print(model_rf.predict_proba(last_row_data))