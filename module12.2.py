import requests

city = input("Enter your city: ")

api_key = '079b6a2c7da7ad5669c5dca1759-----'
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

response = requests.get(url)
data = response.json()


description = data["weather"][0]["description"]
feel_like_temp = data["main"]["feels_like"]
temp_in_kelvin = data["main"]["temp"]
temp_in_celsius = temp_in_kelvin - 273.15
feel_like_temp_cel = feel_like_temp - 273.15


print(f"Weather in {city.upper()}: {description}")
print(f"Temperature is {temp_in_celsius:.2f} °C but it feels like {feel_like_temp_cel:.2f} °C.")
