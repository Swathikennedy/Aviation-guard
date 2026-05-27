import pandas as pd
from sklearn.ensemble import IsolationForest
import random

# Generate sample data
def generate_data():
    data = []
    for i in range(100):
        duty = random.uniform(6, 13)
        rest = random.uniform(8, 14)
        data.append([duty, rest])
    return pd.DataFrame(data, columns=["duty_hours", "rest_hours"])

df = generate_data()

model = IsolationForest(contamination=0.1)
model.fit(df)

def get_anomaly_score(duty, rest):
    value = [[duty, rest]]
    prediction = model.predict(value)
    return "Anomaly" if prediction[0] == -1 else "Normal"