import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import pickle
import os

# Load dataset
data_path = 'data/wind_data.csv'
if not os.path.exists(data_path):
    print(f"Error: {data_path} not found.")
    exit(1)

df = pd.read_csv(data_path)

# Data Preprocessing
# Check for null values (though our synthetic data is clean, good practice)
df.dropna(inplace=True)

# Select features and target
# Features: Wind Speed, Wind Direction, Theoretical Power Curve, Ambient Temperature
# Target: ActivePower (kW)
X = df[['Wind Speed (m/s)', 'Wind Direction (°)', 'Theoretical_Power_Curve (KWh)', 'Ambient Temperature (°C)']]
y = df['ActivePower (kW)']

# Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model Building
# Using Random Forest Regressor
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print(f"Model Training Completed.")
print(f"R2 Score: {r2:.4f}")
print(f"MAE: {mae:.4f}")
print(f"MSE: {mse:.4f}")

# Save the model
model_dir = 'Flask - Wind-Mill-Power-Prediction'
if not os.path.exists(model_dir):
    os.makedirs(model_dir)

model_path = os.path.join(model_dir, 'power_prediction.sav')
pickle.dump(model, open(model_path, 'wb'))
print(f"Model saved to {model_path}")
