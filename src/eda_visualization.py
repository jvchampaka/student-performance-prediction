import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("data/student_data.csv")

# Set style
sns.set(style="whitegrid")

# 1️⃣ Study Hours vs Previous Score
plt.figure()
sns.scatterplot(
    x="study_hours",
    y="previous_score",
    hue="final_result",
    data=data
)
plt.title("Study Hours vs Previous Score")
plt.show()

# 2️⃣ Attendance vs Final Result
plt.figure()
sns.boxplot(
    x="final_result",
    y="attendance",
    data=data
)
plt.title("Attendance vs Final Result")
plt.show()

# 3️⃣ Pass vs Fail Count
plt.figure()
sns.countplot(
    x="final_result",
    data=data
)
plt.title("Pass vs Fail Distribution")
plt.show()
