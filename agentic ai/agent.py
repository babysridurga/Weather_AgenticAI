import requests
from groq import Groq

# Initialize Groq client
client = Groq(
    api_key="your_groq_api_key_here",  # Replace with your Groq API key
)

# OpenWeather API key
# Replace with your OpenWeather API key
OPENWEATHER_API_KEY = "your_openweather_api_key_here"

# Function to fetch weather


def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        humidity = data['main']['humidity']
        return f"Temperature: {temp}°C, Condition: {desc}, Humidity: {humidity}%"
    else:
        return "Weather data not available."

# Function to generate AI response with Groq


def get_ai_response(user_query, weather_info):
    prompt = f"""
    User asked: "{user_query}"
    Weather API says: {weather_info}
    
    Please provide a natural and helpful answer for the user.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Example Groq-supported model
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=200
    )
    return response.choices[0].message.content


# ------------------- MAIN -------------------
if __name__ == "__main__":
    # Ask user for input
    user_query = input(
        "Ask me about the weather (e.g., 'What is the weather in Delhi today?'): ")

    # Extract city name (basic split, could be improved with NLP)
    words = user_query.split()
    city = None
    for i, word in enumerate(words):
        if word.lower() == "in" and i + 1 < len(words):
            city = words[i + 1]
            break

    if city:
        weather_info = get_weather(city)
        final_response = get_ai_response(user_query, weather_info)
        print("\nWeather Info (API):", weather_info)
        print("Groq AI Response:", final_response)
    else:
        print("⚠️ Could not detect city in your query. Please ask like: 'What is the weather in London?'")
# # Example run
# city = "Mamidikuduru"
# user_query = f"What is the weather in {city} today?"
# weather_info = get_weather(city)
# final_response = get_ai_response(user_query, weather_info)

# print("Weather Info (API):", weather_info)
# print("Groq AI Response:", final_response)
