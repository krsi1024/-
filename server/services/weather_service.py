import random
import requests
from datetime import date, timedelta, datetime
from models import db, WeatherTide


WEATHER_TYPES = ['晴', '多云', '阴', '小雨', '阵雨', '多云转晴', '晴转多云']
WIND_TYPES = ['东风3级', '东南风2级', '南风3级', '西南风2级', '北风4级', '东北风3级', '微风']


def _random_time(hour_min, hour_max, minute_min=0, minute_max=59):
    h = random.randint(hour_min, hour_max)
    m = random.randint(minute_min, minute_max)
    return f'{h:02d}:{m:02d}'


def _generate_tide_data():
    return {
        'high_tide_1': _random_time(4, 6),
        'low_tide_1': _random_time(10, 12),
        'high_tide_2': _random_time(16, 18),
        'low_tide_2': _random_time(22, 23),
        'tide_height_high': round(random.uniform(2.5, 4.5), 1),
        'tide_height_low': round(random.uniform(0.3, 1.2), 1),
    }


def _fetch_real_weather():
    try:
        resp = requests.get(
            'https://restapi.amap.com/v3/weather/weatherInfo',
            params={'key': '4ef7e2b5e23915839e89498dbd5d4245', 'city': '330900', 'extensions': 'all'},
            timeout=5
        )
        data = resp.json()
        if data.get('status') == '1' and data.get('forecasts'):
            casts = data['forecasts'][0].get('casts', [])
            result = []
            for c in casts:
                result.append({
                    'date': c['date'],
                    'weather': c['dayweather'],
                    'temp_high': int(c['daytemp']),
                    'temp_low': int(c['nighttemp']),
                    'wind': c['daywind'] + '风' + c['daypower'] + '级',
                    'humidity': random.randint(55, 85),
                })
            return result
    except Exception:
        pass
    return None


def _generate_fake_weather(target_date):
    month = target_date.month
    if month in (6, 7, 8):
        base_high, base_low = 32, 25
    elif month in (12, 1, 2):
        base_high, base_low = 10, 3
    elif month in (3, 4, 5):
        base_high, base_low = 20, 12
    else:
        base_high, base_low = 25, 18

    return {
        'weather': random.choice(WEATHER_TYPES),
        'temp_high': base_high + random.randint(-3, 3),
        'temp_low': base_low + random.randint(-3, 3),
        'wind': random.choice(WIND_TYPES),
        'humidity': random.randint(55, 85),
    }


def get_weather_tides():
    today = date.today()
    end_date = today + timedelta(days=7)
    needed_dates = [today + timedelta(days=i) for i in range(8)]

    existing = WeatherTide.query.filter(
        WeatherTide.date >= today,
        WeatherTide.date <= end_date
    ).all()
    existing_map = {r.date: r for r in existing}

    missing_dates = [d for d in needed_dates if d not in existing_map]

    if missing_dates:
        real_weather = _fetch_real_weather()
        real_map = {}
        if real_weather:
            for w in real_weather:
                try:
                    d = datetime.strptime(w['date'], '%Y-%m-%d').date()
                    real_map[d] = w
                except (ValueError, KeyError):
                    pass

        for d in missing_dates:
            if d in real_map:
                w = real_map[d]
            else:
                w = _generate_fake_weather(d)

            tide = _generate_tide_data()

            record = WeatherTide(
                date=d,
                weather=w['weather'],
                temp_high=w['temp_high'],
                temp_low=w['temp_low'],
                wind=w['wind'],
                humidity=w['humidity'],
                high_tide_1=tide['high_tide_1'],
                low_tide_1=tide['low_tide_1'],
                high_tide_2=tide['high_tide_2'],
                low_tide_2=tide['low_tide_2'],
                tide_height_high=tide['tide_height_high'],
                tide_height_low=tide['tide_height_low'],
            )
            db.session.add(record)
            existing_map[d] = record

        db.session.commit()

    result = []
    for d in needed_dates:
        r = existing_map.get(d)
        if r:
            result.append(r.to_dict())

    return result
