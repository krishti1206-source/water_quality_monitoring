import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("dataset/water_potability.csv")

# Features and Target
X = data.drop("Potability", axis=1)
y = data["Potability"]

# Missing values fill
imputer = SimpleImputer(strategy="mean")
X = imputer.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy : {accuracy:.2%}")

# Save model and imputer
joblib.dump(model, "model.pkl")
joblib.dump(imputer, "imputer.pkl")

print("✅ model.pkl created")
print("✅ imputer.pkl created")