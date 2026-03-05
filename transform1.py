import pandas as pd 

def transform_data(raw_json):
    # Lay danh sach tu JSON
    data_list = raw_json['list']

    # Tao DataFrame nho tu components
    df = df.DataFrame([data_list['components']])

    # Tinh toan then chi so canh bao (VD: AQI > 100 la Unhealthy)
    df['aqi'] = data_list[0]['main']['aqi']
    df['status'] = df['aqi'].apply(lambda x: 'O nhiem' if x > 3 else 'Sach')

    # Them timestamp chuan ISO cho MongoDB
    df['timestamp'] = pd.to_datetime(data_list['dt'], unit = 's')

    # Tra ve dictionary de insert vao MongoDB
    return df.to_dict(orient = 'records')
