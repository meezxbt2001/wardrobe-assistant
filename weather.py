import requests
import os                        # imports the whole os module
from dotenv import load_dotenv  

load_dotenv()

def get_weather(city):
    api_key = os.getenv("WEATHER_API_KEY")
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        print(f"Weather API error: {data.get('message')}")
        return None
    
    temperature = data["main"]["temp"]
    condition = data["weather"][0]["description"]
    
    return f"{temperature}°C, {condition}"
 
print(get_weather("London"))