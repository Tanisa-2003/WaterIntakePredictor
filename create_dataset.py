import pandas as pd

# Create dataset
data = {
    'Steps': [2000, 4000, 6000, 8000, 10000, 12000, 14000, 16000, 18000, 20000],
    'WaterIntake': [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5]
}

# Save as CSV
df = pd.DataFrame(data)
df.to_csv('water_steps.csv', index=False)
print("Dataset created: water_steps.csv")
