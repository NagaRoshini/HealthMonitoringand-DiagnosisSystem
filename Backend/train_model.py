import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Dataset directly in code
data = {
    "age": [25, 50, 30, 45, 60],
    "bp": [120, 140, 130, 150, 135],
    "sugar": [90, 150, 100, 160, 110],
    "cholesterol": [180, 220, 200, 240, 210],
    "fever": [1, 1, 0, 0, 1],
    "cough": [1, 0, 1, 0, 1],
    "fatigue": [1, 0, 1, 0, 1],
    "nausea": [0, 1, 0, 1, 1],
    "headache": [0, 1, 1, 0, 1],
    "breath": [0, 1, 0, 1, 1],
    "disease": ["Flu", "Heart Disease", "Cold", "Heart Disease", "Flu"]
}

df = pd.DataFrame(data)

X = df.drop("disease", axis=1)
y = df["disease"]

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))
print("✅ Model trained and saved as model.pkl")
