from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix , accuracy_score
from imblearn.over_sampling import SMOTE
from fetch_data import data
from data_processing import calculate_indicators 
import pandas as pd 

from test import data
# Assuming 'data' contains your features and 'target' is your target variable
X = data.drop(columns=['target'])  # Replace 'target' with your actual target column name
y = data['target']  # This should be your target variable


# Assuming X and y are your features and target variable
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Logistic Regression with Hyperparameter Tuning
param_grid = {'C': [0.01, 0.1, 1, 10, 100]}
grid_search = GridSearchCV(LogisticRegression(), param_grid, cv=5)
grid_search.fit(X_train_scaled, y_train)

# Evaluate the model
y_pred_LR = grid_search.predict(X_test_scaled)
accuracy_LR = accuracy_score(y_test, y_pred_LR)

print(f"accuracy: {accuracy_LR}")
print(confusion_matrix(y_test, y_pred_LR))
print(classification_report(y_test, y_pred_LR))

'''import joblib

# Save the best model from GridSearchCV
joblib.dump(grid_search.best_estimator_, 'logistic_regression_model.pkl')

# Save the scaler
joblib.dump(scaler, 'scaler.pkl')'''