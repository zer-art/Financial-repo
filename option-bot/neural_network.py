import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from data_processing import calculate_indicators , find_divergences 
from data_processing import data
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense




# Assuming 'data' contains your features and 'target' is your target variable
X = data.drop(columns=['target'])  # Replace 'target' with your actual target column name
y = data['target']  # This should be your target variable


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)




# Create the model
model = Sequential()
model.add(Dense(64, input_dim=X_train.shape[1], activation='relu'))
model.add(Dense(32, activation='relu'))
model.add(Dense(1, activation='sigmoid'))  # Output layer for binary classification

# Compile the model
model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
# Train the model
model.fit(X_train, y_train, epochs=100, batch_size=32, validation_split=0.2)
# Evaluate the model
loss, accuracy = model.evaluate(X_test, y_test)
print(f'Test Accuracy: {accuracy:.2f}')

