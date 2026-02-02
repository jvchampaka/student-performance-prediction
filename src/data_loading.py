import pandas as pd

# Load dataset
data = pd.read_csv("data/student_data.csv")

# Display first 5 rows
print("First 5 rows of dataset:")
print(data.head())

# Basic info
print("\nDataset Information:")
print(data.info())

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())
