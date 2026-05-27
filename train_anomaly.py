import numpy as np
from ml.anomaly_model import train_anomaly_model

# Sample dataset (5 features)
data = np.array([
    [10, 8, 2, 40, 1],
    [12, 7, 3, 50, 2],
    [8, 10, 1, 30, 0],
    [14, 5, 4, 60, 3],
    [16, 4, 5, 70, 4],  # anomaly-like
])

train_anomaly_model(data)