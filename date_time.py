
import json
import re
import urllib.request
from urllib.parse import urlencode
from datetime import datetime
from zoneinfo import ZoneInfo


# DETECT DATE AND TIME QUESTIONS

def is_datetime_query(query):

    query = query.lower().replace("&", "and").strip()

    keywords = [
        "current time", "what time", "time now",
        "current date", "today's date",
        "what date", "date today",
        "date and time", "time and date",
        "time in", "date in",
        "local time", "world time",
        "current time in", "current date in",
        "today in", "clock",
        "neram enna", "mani enna",
        "innaiku date", "innaiku enna date",
        "ippo time", "anga time enna",
        "time sollu", "date sollu"
    ]

    location_time_pattern = re.search(
        r"\b(time|date)\s+(in|at|for)\s+.+",
        query
    )

    location_first_pattern = re.search(
        r".+\b(time|date)(\s+now|\s+today)?\s*[?!.]*$",
        query
    )

    tamil_pattern = re.search(
        r".+\s+(la|il)\s+(ippo\s+)?(time|neram|mani)\b",
        query
    )

    return (
        any(word in query for word in keywords)
        or bool(location_time_pattern)
        or bool(location_first_pattern)
        or bool(tamil_pattern)
    )


# EXTRACT LOCATION FROM DATE/TIME QUESTION

def extract_datetime_location(question):

    query = question.lower().replace("&", "and").strip()

    query = re.sub(
        r"^(please\s+)?(tell me\s+)?(what is\s+|what's\s+)?"
        r"(the\s+)?(current\s+)?",
        "",
        query
    )

    patterns = [
        r"^(?:date and time|time and date|time|date)\s+(?:in|at|for)\s+(.+)$",
        r"^(?:current\s+)?(?:date and time|time and date|time|date)\s+(?:in|at|for)\s+(.+)$",
        r"^(.+?)\s+(?:current\s+)?(?:date and time|time|date)(?:\s+now|\s+today)?$",
        r"^(.+?)\s+(?:la|il)\s+(?:ippo\s+)?(?:time|neram|mani)(?:\s+enna)?$"
    ]

    for pattern in patterns:
        match = re.search(pattern, query)
        if match:
            location = match.group(1).strip()
            location = re.sub(
                r"\b(right now|now|today|please|currently)\b",
                "",
                location
            ).strip(" ,?.!")
            if location:
                return location

    return None


# COUNTRY TIMEZONE SHORTCUTS

COUNTRY_TIMEZONES = {
    "malaysia": ("Asia/Kuala_Lumpur", "Kuala Lumpur, Malaysia"),
    "singapore": ("Asia/Singapore", "Singapore"),
    "india": ("Asia/Kolkata", "India"),
    "uae": ("Asia/Dubai", "United Arab Emirates"),
    "united arab emirates": ("Asia/Dubai", "United Arab Emirates"),
    "dubai": ("Asia/Dubai", "Dubai, United Arab Emirates"),
    "japan": ("Asia/Tokyo", "Japan"),
    "tokyo": ("Asia/Tokyo", "Tokyo, Japan"),
    "china": ("Asia/Shanghai", "China"),
    "united kingdom": ("Europe/London", "United Kingdom"),
    "uk": ("Europe/London", "United Kingdom"),
    "london": ("Europe/London", "London, United Kingdom"),
    "thailand": ("Asia/Bangkok", "Thailand"),
    "south korea": ("Asia/Seoul", "South Korea"),
    "indonesia": ("Asia/Jakarta", "Indonesia"),
    "new zealand": ("Pacific/Auckland", "New Zealand")
}


# FIND TIMEZONE USING OPEN-METEO GEOCODING

def find_timezone(location):

    normalized = location.strip().lower()

    if normalized in COUNTRY_TIMEZONES:
        timezone_name, display_name = COUNTRY_TIMEZONES[normalized]
        return timezone_name, display_name

    geo_url = (
        "https://geocoding-api.open-meteo.com/v1/search?"
        + urlencode({
            "name": location,
            "count": 10,
            "language": "en",
            "format": "json"
        })
    )

    with urllib.request.urlopen(geo_url, timeout=20) as response:
        geo_data = json.loads(response.read().decode("utf-8"))

    places = geo_data.get("results", [])

    if not places:
        return None, None

    place = None

    for result in places:
        if result.get("name", "").lower() == normalized:
            place = result
            break

    if place is None:
        place = places[0]

    timezone_name = place.get("timezone")

    if not timezone_name:
        return None, None

    display_name = place.get("name", location)

    country = place.get("country", "")
    if country:
        display_name = f"{display_name}, {country}"

    return timezone_name, display_name


# GET CURRENT DATE AND TIME

def get_datetime_report(location=None):

    try:
        if not location:
            now = datetime.now().astimezone()
            place_name = "your local time"

        else:
            timezone_name, place_name = find_timezone(location)

            if not timezone_name:
                return (
                    f"Sorry Sir, I couldn't identify the time zone for "
                    f"{location}. Please provide a city name."
                )

            now = datetime.now(ZoneInfo(timezone_name))

        return (
            f"Certainly, Sir. The current date and time for "
            f"{place_name} is "
            f"{now.strftime('%A, %d %B %Y')} at "
            f"{now.strftime('%I:%M:%S %p')}."
        )

    except Exception as error:
        return f"Sorry Sir, I couldn't retrieve the date and time: {error}"








