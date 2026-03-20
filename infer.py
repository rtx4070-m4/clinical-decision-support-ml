
import joblib
import pandas as pd

model = joblib.load("ml/model.pkl")

def detect(df):
    df['anomaly'] = model.predict(df[['heart_rate','spo2','temperature']])
    return df
