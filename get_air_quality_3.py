import os
import requests
from pymongo import MongoClient
from datetime import datetime 

# Doc secret tu moi truong cua GitHub Runner
API_KEY = os.getenv("AIR_API_KEY")
MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client["A01"] # Ten Database 
collection = db["hanoi_readings"] # Ten Colletion (tuong duong bang)

CITY_NAME = "Hanoi"
# Toa do Ha Noi (Lat/Lon)
LAT = 21.0285
LON = 105.8542

def fetch_and_save():
    try:
        url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={LAT}&lon={LON}&appid={API_KEY}"
        
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            # SUA LOI TYPEERROR: Them  de lay phan tu dau tien cua danh sach
            raw_reading = data['list']

            # Chuan bi Document de luu vao NoSQL 
            document = {
                "city": "Hanoi",
                "time": datetime.fromtimestamp(raw_reading[0]['dt']),
                "aqi": raw_reading[0]['main']['aqi'],
                "components": raw_reading[0]['components']
            }

            # Ghi du lieu vao MongoDB
            result = collection.insert_one(document)
            print(f"✅ Da luu du lieu vao MongoDB! ID: {result.inserted_id}")
        else:
            print(f"❌ Loi API: {response.status_code}")
    except Exception as e:
        print(f"⚠️ Co loi xay ra: {e}")

if __name__ == "__main__":
    fetch_and_save()
