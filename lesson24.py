import requests, json, os
from datetime import datetime, timezone, timedelta

def input_locale(api_key:str):
    area = input('지역을 입력하세요(한글가능) >>> ')
    return f'http://api.openweathermap.org/geo/1.0/direct?q={area},kr&appid={api_key}', area


def load_config(filename: str):
    with open(filename, 'r', encoding='utf-8') as f:
        cfg = json.load(f)
        return cfg['BASE_URL'], cfg['API_KEY']

def get_lat_lon(url:str):
    res = requests.get(url)
    res.raise_for_status() # 호출이 실패하면 에러를 유발시킴
    result = res.json()[0] # result는 결과의 첫번째 항목
    return str(result['lat']), str(result['lon'])

def make_url(base_url:str, lat:str, lon:str, api_key:str)->str:
    return f'{base_url}?lat={lat}&lon={lon}&units=metric&appid={api_key}'

def dt_to_local_time(dt:int, tz:int) -> str:
    tmz = timezone(timedelta(seconds=tz)) #타임존
    local_dt = datetime.fromtimestamp(dt, tz=tmz) 
    return local_dt.strftime("%Y년 %m월 %d일, %H:%M:%S") # 사람이 읽기 쉬운 포맷으로 변환

def request_weather(url:str):
    res = requests.get(url)
    res.raise_for_status()

    with open('weather.json', 'w', encoding='utf-8') as f:
        json.dump(res.json(), f, indent=True, ensure_ascii=False)

        di = res.json()
        print(tuple(di.keys()))

        li_weather = di['weather']
        print('현재 날씨:', li_weather[0]['main'])
        print('현재 날씨 설명:', li_weather[0]['description'])

        di_main = di['main']
        print('현재 온도:', di_main['temp'])
        print('체감 온도:', di_main['feels_like'])
        print('최저 기온:', di_main['temp_min'])
        print('최고 기온:', di_main['temp_max'])
        print('기압:', di_main['pressure'])
        print('습도:', di_main['humidity'])

        di_sys = di['sys']
        print('일출시간:', dt_to_local_time(di_sys['sunrise'], di['timezone']))
        print('일몰시간:', dt_to_local_time(di_sys['sunset'], di['timezone']))

        
        print('현재시간:', dt_to_local_time(di['dt'], di['timezone']))


if __name__ == '__main__':
    base_url, api_key = load_config('weather_config.json')
    geo_url, area = input_locale(api_key)
    lat, lon  = get_lat_lon(geo_url)
    print(f'{area}지역의 위도: {lat}, 경도: {lon}')
    url = make_url(base_url, lat, lon, api_key)
    request_weather(url)


    
    # 37.2633325, 127.0287472


