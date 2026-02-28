import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import pickle

# Load dataset
data = pd.read_csv("Dataset/health_dataset.csv")

print("Dataset Loaded Successfully!")
print(data.head())

# Encode categorical columns
le = LabelEncoder()
data['Gender'] = le.fit_transform(data['Gender'])
data['Activity'] = le.fit_transform(data['Activity'])
data['Goal'] = le.fit_transform(data['Goal'])

# Split features and target
X = data.drop('Calories', axis=1)
y = data['Calories']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Evaluate model
pred = model.predict(X_test)
print("Model MAE:", mean_absolute_error(y_test, pred))

# Save model
pickle.dump(model, open('diet_model.pkl', 'wb'))

print("Model saved successfully!")