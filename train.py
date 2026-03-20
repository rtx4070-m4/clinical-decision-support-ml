
import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_parquet("storage/silver")
X = df[['heart_rate','spo2','temperature']]

model = IsolationForest(contamination=0.03)
model.fit(X)

joblib.dump(model, "ml/model.pkl")
print("Model trained")
