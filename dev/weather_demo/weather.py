import pyowm

owm = pyowm.OWM('715fcbb0d9b9abc0c39041c95e4070db')
mar= owm.weather_manager()

city = 'Ho, GH'

obser = mar.weather_at_place('Ghana')
weather = obser.weather

tem = weather.temperature('celsius')['temp']
statu = weather.detailed_status
humidity =weather.humidity

print(weather.wind())
print(weather.humidity)