# 🥗 Machine Learning Based Personalized Diet Recommendation System

A web-based application that provides personalized diet recommendations using Machine Learning (Random Forest Algorithm).

---

## 📌 Project Overview

This system predicts a user's daily calorie requirement based on:

- Age  
- Height  
- Weight  
- BMI  
- Fitness Goal (Weight Loss / Maintain / Gain)

After prediction, the system recommends suitable Indian food items based on calorie needs and fat content.

---

## 🧠 Machine Learning Details

- **Algorithm Used:** Random Forest Regressor  
- **Problem Type:** Regression  
- **Target Variable:** Daily Calorie Requirement  
- **Features Used:**
  - Age
  - Height
  - Weight
  - BMI
  - Goal

### Why Random Forest?
- Handles non-linear relationships
- Reduces overfitting
- Provides better prediction accuracy
- Works well with health-related datasets

---

## 🏗️ Tech Stack

- Python  
- Flask  
- Pandas  
- NumPy  
- Scikit-learn  
- HTML  
- PythonAnywhere (Deployment)

---

## 📂 Project Structure

mysite/
│
├── flask_app.py  
├── diet_model.pkl  
├── indian_food_nutrition_dataset.csv  
├── templates/  
│   ├── index.html  
│   └── result.html  

---

## ⚙️ How the System Works

1. User enters personal details.
2. BMI is calculated using height and weight.
3. Random Forest model predicts daily calorie requirement.
4. Food dataset is filtered based on:
   - Calorie requirement
   - Fitness goal
   - Fat content
5. Top 5 suitable Indian food items are displayed.

---

## 🎯 Goal-Based Recommendation Logic

### 🔹 Weight Loss
- Low calorie foods  
- Low fat foods  

### 🔹 Weight Gain
- Higher calorie foods  
- Higher fat foods  

### 🔹 Maintain
- Balanced calorie range foods  

---

## 🧪 How to Run Locally

### Install dependencies

pip install flask pandas numpy scikit-learn

### Run the application

python flask_app.py

### Open in browser

http://127.0.0.1:5000

---

## 🌐 Deployment

The project is deployed using PythonAnywhere Free Plan.

---

## 📈 Future Improvements

- Add breakfast/lunch/dinner separation  
- Add protein-based filtering  
- Improve UI using CSS  
- Add authentication system  
- Enhance model accuracy with larger datasets  

---

## 👨‍🎓 Author

Ganesh  
B.Tech Student  
Machine Learning Internship Project  

---

## ✅ Project Status

✔ Model Trained  
✔ BMI Calculation Implemented  
✔ Goal-Based Food Filtering  
✔ Web Application Functional  
✔ Successfully Deployed  
