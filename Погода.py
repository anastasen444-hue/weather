import urllib.request
import json

latitude = 53.514
longitude = 49.407

url = (f"https://api.open-meteo.com/v1/forecast"
       f"?latitude={latitude}&longitude={longitude}"
       f"&current_weather=true")

try:
       with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())

        temperature = data['current_weather']['temperature']
        wind_speed = data['current_weather']['windspeed']

        print(f"Прогноз погоды для Тольятти:")
        print(f"Температура: {temperature}°C")
        print(f"Скорость ветра: {wind_speed} км/ч")

except urllib.error.URLError as e:
    print(f"Ошибка при запросе к API: {e.reason}")
except json.JSONDecodeError:
    print("Ошибка: получен неверный формат данных от сервера.")
except KeyError as e:
    print(f"Ошибка: в данных отсутствует ключ {e}. Возможно, изменилась структура ответа API.")