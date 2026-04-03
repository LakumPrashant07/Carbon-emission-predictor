import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error
import numpy as np
import pickle

# Load dataset
data = pd.read_csv("C:/Users/inspi/Desktop/co2 predictor/backend/owid-co2-data.csv")

# ✅ FIXED COLUMN LIST (comma added)
data = data[['country', 'year',
             'coal_co2', 'gas_co2', 'oil_co2',
             'cement_co2', 'land_use_change_co2',
             'co2']]

# Drop null values
data = data.dropna()

# Convert country to numeric
data['country'] = data['country'].astype('category')
data['country_code'] = data['country'].cat.codes

# Features
X = data[['country_code', 'year','coal_co2', 'gas_co2',
          'oil_co2', 'cement_co2',
          'land_use_change_co2']]

# Targets (multi-output)
y = data[['co2', 'coal_co2', 'gas_co2',
          'oil_co2', 'cement_co2',
          'land_use_change_co2']]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor()

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("R2 Score:", r2)
print("RMSE:", rmse)

# Save model
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(data[['country', 'country_code']], open("columns.pkl", "wb"))

print("Model saved successfully!")