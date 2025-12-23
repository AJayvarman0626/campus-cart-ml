from joblib import load

model = load("model.joblib")

def predict_category(semester, regulation, category):
    prediction = model.predict([[semester, regulation, category]])
    return int(prediction[0])
