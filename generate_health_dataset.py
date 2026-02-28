import pandas as pd
import random

data = []

for i in range(100):
    age = random.randint(18, 40)
    gender = random.choice(["M", "F"])
    height = random.randint(150, 185)
    weight = random.randint(45, 100)
    activity = random.choice(["Low", "Moderate", "High"])
    goal = random.choice(["Loss", "Maintain", "Gain"])

    calories = 2000

    if goal == "Loss":
        calories -= 300
    elif goal == "Gain":
        calories += 300

    if activity == "High":
        calories += 200
    elif activity == "Low":
        calories -= 200

    data.append([age, gender, height, weight, activity, goal, calories])

df = pd.DataFrame(data, columns=[
    "Age", "Gender", "Height_cm", "Weight_kg", "Activity", "Goal", "Calories"
])

df.to_csv("health_dataset.csv", index=False)

print("Dataset created successfully!")