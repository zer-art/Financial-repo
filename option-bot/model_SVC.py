import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import StandardScaler
from test import data

# Assuming 'data' contains your features and 'target' is your target variable
X = data.drop(columns=['target'])  # Replace 'target' with your actual target column name
y = data['target']  # This should be your target variable

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=1, stratify=y)

# Standardize the features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Initialize and fit the SVM model
svm_classifier = SVC(kernel='linear', C=1.0, random_state=42, probability=True)  # Set probability=True
svm_classifier.fit(X_train_scaled, y_train)

# Make predictions
y_pred_proba = svm_classifier.predict_proba(X_test_scaled)  # Get probabilities
confidence_threshold = 0.7  # Set your desired confidence threshold

# Apply the threshold to determine predictions
y_pred_SVC = (y_pred_proba[:, 1] > confidence_threshold).astype(int)  # Predict class 1 only if probability > threshold

# Optional: Count how many predictions were made
num_predictions = np.sum(y_pred_SVC)
print(f"Number of confident predictions: {num_predictions}")

# Evaluate the model
accuracy_SVC = accuracy_score(y_test, y_pred_SVC)
print(confusion_matrix(y_test, y_pred_SVC))
print(f"Overall Accuracy: {accuracy_SVC:.2f}")

# Calculate accuracy of confident predictions
confident_indices = np.where(y_pred_SVC != -1)[0]  # Get indices of confident predictions
if len(confident_indices) > 0:
    confident_accuracy = accuracy_score(y_test.iloc[confident_indices], y_pred_SVC[confident_indices])
    print(f"Accuracy of Confident Predictions: {confident_accuracy:.2f}")
else:
    print("No confident predictions were made.")

