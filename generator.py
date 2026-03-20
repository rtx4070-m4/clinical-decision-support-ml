
import random
from datetime import datetime

def vitals():
    return {
        "patient_id": random.randint(1,10000),
        "heart_rate": random.randint(50,150),
        "spo2": random.randint(80,100),
        "temperature": round(random.uniform(35,40),2),
        "timestamp": str(datetime.now())
    }

def ehr():
    return {
        "patient_id": random.randint(1,10000),
        "diagnosis": random.choice(["Hypertension","Diabetes","Normal"]),
        "medication": random.choice(["DrugA","DrugB","None"]),
        "timestamp": str(datetime.now())
    }
