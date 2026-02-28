from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load trained ML model
model = pickle.load(open("Model/diet_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    # ------------------ USER INPUT ------------------
    features = [float(x) for x in request.form.values()]

    age = features[0]
    gender = features[1]
    height_cm = features[2]
    weight = features[3]
    activity = features[4]
    goal = features[5]   # 0=Loss, 1=Maintain, 2=Gain

    # ------------------ BMI CALCULATION ------------------
    height_m = height_cm / 100
    bmi = round(weight / (height_m * height_m), 2)

    # ------------------ CALORIE PREDICTION ------------------
    final = np.array([features])
    prediction = model.predict(final)
    calories_needed = round(prediction[0])

    # ------------------ LOAD FOOD DATASET ------------------
    food_data = pd.read_csv(
        "Dataset/indian_food_nutrition_dataset.csv",
        engine="python",
        on_bad_lines="skip"
    )

    # ------------------ GOAL BASED FILTERING ------------------

    # Weight Loss → Low calorie + Low fat
    if goal == 0:
        recommended_food = food_data[
            (food_data["Calories (kcal)"] <= calories_needed / 6) &
            (food_data["Fats (g)"] < 10)
        ].head(5)

    # Weight Gain → Higher calorie foods
    elif goal == 2:
        recommended_food = food_data[
            (food_data["Calories (kcal)"] >= calories_needed / 6) &
            (food_data["Fats (g)"] >= 10)
        ].head(5)

    # Maintain → Balanced range
    else:
        recommended_food = food_data[
            (food_data["Calories (kcal)"] >= calories_needed / 6 - 50) &
            (food_data["Calories (kcal)"] <= calories_needed / 6 + 50)
        ].head(5)

    foods = recommended_food["Food Name"].tolist()

    return render_template(
        "result.html",
        prediction=calories_needed,
        bmi=bmi,
        foods=foods
    )

if __name__ == "__main__":
    app.run()