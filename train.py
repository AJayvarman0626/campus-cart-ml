from sklearn.tree import DecisionTreeClassifier
from joblib import dump
from app.data import get_training_data

df = get_training_data()

X = df[["semester", "regulation", "category"]]
y = df["recommended"]

model = DecisionTreeClassifier()
model.fit(X, y)

dump(model, "model.joblib")

print("✅ Model trained and saved as model.joblib")
