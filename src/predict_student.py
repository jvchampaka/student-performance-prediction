import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

# Load dataset
data = pd.read_csv("data/student_data.csv")

# Features and target
X = data[["study_hours", "attendance", "previous_score"]]
y = data["final_result"]

# Encode target
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Train model
model = LogisticRegression()
model.fit(X, y_encoded)

print("Enter student details for prediction:")

study_hours = float(input("Study hours per day: "))
attendance = float(input("Attendance percentage: "))
previous_score = float(input("Previous exam score: "))

# Create input dataframe
input_data = pd.DataFrame(
    [[study_hours, attendance, previous_score]],
    columns=["study_hours", "attendance", "previous_score"]
)

# Predict
prediction = model.predict(input_data)
result = label_encoder.inverse_transform(prediction)

print("\nPrediction Result:", result[0])
