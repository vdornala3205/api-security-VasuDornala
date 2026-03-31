import os
import requests
from dotenv import load_dotenv

# Task 1: Load environment variables from .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

print(f"DEBUG: My key is {API_KEY}") # REMOVE THIS after testing!

def get_clinic_weather(city_code):
    """
    Fetches weather alerts for clinic locations.
    Note: We use city codes or IDs where possible to minimize 
    transmission of plain-text location names.
    """
    
    # Task 3: Privacy Protection
    # Removed the line: print(f"Fetching weather for: {city}...")
    # REASON: HIPAA privacy control and
    # GDPR protection law
        
    url = f"https://api.openweathermap.org/data/2.5/weather?id={city_code}&appid={API_KEY}"
    
    try:
        response = requests.get(url)
        
    # Task 2: Handle Rate Limiting and Errors Gracefully
        if response.status_code == 429:
            return "System busy: Too many requests. Please try again in a minute."
        
        if response.status_code != 200:
            return f"Error: Unable to retrieve weather data (Status: {response.status_code})"
            
        data = response.json()
        weather_desc = data["weather"][0]["description"]
        return f"Current conditions: {weather_desc}"

    except requests.exceptions.RequestException as e:
        # Catching network-level errors to prevent application crashes
        return "Service currently unavailable. Please check your connection."

# Example Usage
if __name__ == "__main__":
    # Example city code (e.g., 5368361 for Los Angeles)
    print(get_clinic_weather("5368361"))