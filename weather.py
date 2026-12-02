
import json
from urllib.parse import urlencode
import urllib.request

from ollama_client import ask_ollama


# DETECT WEATHER QUESTIONS

def is_weather_query(query):

    keywords = [
        "weather", "temperature", "forecast",
        "rain", "raining", "rainfall",
        "mazhai", "veyil", "veppam",
        "weather update", "will it rain"
    ]

    query = query.lower()

    return any(word in query for word in keywords)


# EXTRACT WEATHER LOCATION

def extract_weather_location(question):

    prompt = [
        {
            "role": "system",
            "content": """
Extract the city or place requested for weather information.
Understand English, Tamil and Thanglish.
Correct spelling mistakes when identifying a place.
Return ONLY the city or place name.
If no location is mentioned, return NONE.
Do not guess the user's location.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    location = ask_ollama(prompt)

    return location.strip().strip('"').strip("'").strip()


# WEATHER CODE DESCRIPTIONS

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Heavy rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Heavy thunderstorm with hail"
}


# FETCH LIVE WEATHER

def get_weather(city):

    try:
        # Find city coordinates

        geo_url = (
            "https://geocoding-api.open-meteo.com/v1/search?"
            + urlencode({
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            })
        )

        with urllib.request.urlopen(geo_url, timeout=20) as response:
            geo_data = json.loads(response.read().decode("utf-8"))

        places = geo_data.get("results", [])

        if not places:
            return f"Sorry Sir, I couldn't find the location: {city}"

        place = places[0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        city_name = place["name"]
        country = place.get("country", "")

        # Fetch current and seven-day forecast

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,relative_humidity_2m,"
                "apparent_temperature,precipitation,"
                "weather_code,wind_speed_10m"
            ),
            "daily": (
                "weather_code,temperature_2m_max,"
                "temperature_2m_min,precipitation_probability_max"
            ),
            "timezone": "auto",
            "forecast_days": 7
        }

        weather_url = (
            "https://api.open-meteo.com/v1/forecast?"
            + urlencode(params)
        )

        with urllib.request.urlopen(weather_url, timeout=20) as response:
            weather_data = json.loads(response.read().decode("utf-8"))

        current = weather_data["current"]
        daily = weather_data["daily"]

        code = current["weather_code"]

        condition = WEATHER_CODES.get(
            code, "Unknown weather condition"
        )

        report = [
            f"Live Weather Report: {city_name}, {country}",
            f"Updated at: {current['time']}",
            "",
            f"Temperature: {current['temperature_2m']} °C",
            f"Feels like: {current['apparent_temperature']} °C",
            f"Condition: {condition}",
            f"Humidity: {current['relative_humidity_2m']}%",
            f"Wind speed: {current['wind_speed_10m']} km/h",
            f"Precipitation: {current['precipitation']} mm",
            "",
            "7-Day Forecast:"
        ]

        for i in range(len(daily["time"])):

            day = daily["time"][i]

            forecast_code = daily["weather_code"][i]

            forecast_condition = WEATHER_CODES.get(
                forecast_code, "Unknown"
            )

            max_temp = daily["temperature_2m_max"][i]
            min_temp = daily["temperature_2m_min"][i]

            rain_chance = daily[
                "precipitation_probability_max"
            ][i]

            report.append(
                f"{day}: {forecast_condition}, "
                f"Min {min_temp}°C, Max {max_temp}°C, "
                f"Rain chance {rain_chance}%"
            )

        report.append("")
        report.append("Weather data source: https://open-meteo.com/")

        return "\n".join(report)

    except Exception as error:
        return f"Weather service unavailable: {error}"
