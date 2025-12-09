import os
import requests
from google.cloud import vision

OPENWEATHER_KEY = os.environ.get('OPENWEATHER_API_KEY')

def get_weather_sync(city):
    if not OPENWEATHER_KEY:
        raise Exception('OPENWEATHER_API_KEY not set')
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'q': city, 'appid': OPENWEATHER_KEY, 'units': 'metric', 'lang': 'ru'}
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    return {'temp': data['main']['temp'], 'desc': data['weather'][0]['description']}

def analyze_image_with_vision_sync(path):
    try:
        client = vision.ImageAnnotatorClient()
        with open(path, 'rb') as f:
            content = f.read()
        image = vision.Image(content=content)
        labels = client.label_detection(image=image).label_annotations
        texts = client.text_detection(image=image).text_annotations
        return {'labels': [l.description for l in labels[:10]], 'text': texts[0].description if texts else ''}
    except Exception as e:
        return {'labels': [], 'text': ''}
