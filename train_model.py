import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
df = pd.read_csv('water_steps.csv')
X = df[['Steps']]
y = df['WaterIntake']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save trained model
joblib.dump(model, 'model/linear_model.pkl')
print("Model trained and saved as model/linear_model.pkl")
