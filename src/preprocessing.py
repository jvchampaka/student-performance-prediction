import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load dataset
data = pd.read_csv("data/student_data.csv")

# Separate features (X) and target (y)
X = data[["study_hours", "attendance", "previous_score"]]
y = data["final_result"]

# Encode target column (Pass/Fail → 1/0)
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

print("Encoded Target Values:")
print(list(zip(y, y_encoded)))

# Split dataset into train and test
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.3, random_state=42
)

print("\nTraining set size:", X_train.shape)
print("Testing set size:", X_test.shape)
