import requests, schedule, time
import pandas as pd 
from pymongo import MongoClient
from datetime import datetime 

# 1. Cau hinh ket noi MongoDB (Thay bang chuoi URI that)
MONGO_URI = "mongodb+srv://DB01:<db_password>@a01.spziubh.mongodb.net/?appName=A01"
client = MongoClient(MONGO_URI)
db = client["A01"] # Ten Database 
collection = db["hanoi_readings"] # Ten Colletion (tuong duong bang)

# 2. Cau hinh API
API_KEY = "b962479f19f98dc9c2391bed5d9855e7"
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

# Len lich chay moi 5 phut 
schedule.every(5).minutes.do(fetch_and_save)

print("🚀 Script dang chay... Nhan Ctrl+C de dung.")
# Vong lap vo han de duy tri script 
while True:
    schedule.run_pending()
    time.sleep(1)

