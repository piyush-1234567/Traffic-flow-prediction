
import numpy as np
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

np.random.seed(42)

# Generate sample traffic dataset
n = 3000

data = pd.DataFrame({
    "hour": np.random.randint(0, 24, n),
    "day": np.random.randint(0, 7, n),
    "temperature": np.random.uniform(10, 40, n),
    "rain": np.random.randint(0, 2, n)
})

# Simulate realistic traffic patterns
rush_hour = np.where(
    ((data["hour"] >= 7) & (data["hour"] <= 10)) |
    ((data["hour"] >= 17) & (data["hour"] <= 20)),
    800, 200
)

weekend_effect = np.where(data["day"] >= 5, -150, 0)

noise = np.random.normal(0, 100, n)

data["traffic_volume"] = (
    500 + rush_hour + weekend_effect
    - data["rain"] * 100
    + noise
)

data["traffic_volume"] = data["traffic_volume"].clip(lower=50)

# Save dataset
data.to_csv("traffic.csv", index=False)

# Features and target
X = data[["hour", "day", "temperature", "rain"]]
y = data["traffic_volume"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Save model
joblib.dump(model, "model.pkl")

print("Model trained and saved successfully!")
