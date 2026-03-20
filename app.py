
import streamlit as st
import pandas as pd
import os

st.title("Real-Time Healthcare Monitoring")

path = "storage/silver"

if os.path.exists(path):
    df = pd.read_parquet(path)
    st.subheader("Vitals")
    st.line_chart(df[['heart_rate','spo2']])

    alerts = df[(df['heart_rate'] > 120) | (df['spo2'] < 90)]
    st.subheader("Alerts")
    st.dataframe(alerts)
else:
    st.write("Waiting for data...")
