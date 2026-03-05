import requests 
import pandas as pd 
from datetime import datetime 

# Cau hinh 
API_KEY = "b962479f19f98dc9c2391bed5d9855e7"
CITY_NAME = "Hanoi"
# Toa do Ha Noi (Lat/Lon)
LAT = 21.0285
LON = 105.8542

def fetch_air_quality():
    url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={LAT}&lon={LON}&appid={API_KEY}"
    
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        # 1. Trích xuất dữ liệu từ phần tử đầu tiên của danh sách
        main_data = data['list'] 
        aqi = main_data[0]['main']['aqi']
        components = main_data[0]['components']
        timestamp = main_data[0]['dt']

        # 2. Chuyen doi thanh DataFrame bang Pandas
        df = pd.json_normalize(components)
        df['aqi'] = aqi
        df['city'] = CITY_NAME
        df['time'] = pd.to_datetime(timestamp, unit = 's')

        print(f"--- Du lieu moi nhat tai {CITY_NAME} ({df['time']}) ---")
        print(df.to_string(index = False))
        return df
    else:
        print(f"Loi ket noi: {response.status_code}")
        return None
    
if __name__ == "__main__":
    fetch_air_quality()

