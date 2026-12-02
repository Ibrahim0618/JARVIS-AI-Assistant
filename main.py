
import urllib.error
import time

from config import SYSTEM_PROMPT
from ollama_client import ask_ollama
from intent_classifier import classify_intent

from date_time import (
    is_datetime_query,
    extract_datetime_location,
    get_datetime_report
)

from weather import (
    is_weather_query,
    extract_weather_location,
    get_weather
)

from search import (
    needs_web_search,
    search_web,
    init_search_cache,
    cleanup_search_cache
)


messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]

print("\n================================")
print("       J.A.R.V.I.S AI SYSTEM")
print("================================")
print("JARVIS is online. Type 'exit' to stop.\n")


# MAIN JARVIS LOOP

while True:

    user_input = input("YOU: ").strip()

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("\nJARVIS: Goodbye, Sir.")
        break

    if not user_input:
        continue

    try:

        # DATE AND TIME REQUEST

        if is_datetime_query(user_input):

            location = extract_datetime_location(user_input)

            reply = get_datetime_report(location)

            print(f"\nJARVIS: {reply}\n")

            continue

        # WEATHER REQUEST

        if is_weather_query(user_input):

            print("\nJARVIS: Understanding weather request...")

            city = extract_weather_location(user_input)

            if city.upper() == "NONE" or not city:

                print(
                    "\nJARVIS: Which city would you like "
                    "the weather report for, Sir?\n"
                )

                continue

            print(f"JARVIS: Fetching live weather for {city}...")

            reply = get_weather(city)

            print(f"\nJARVIS:\n{reply}\n")

            messages.append({
                "role": "user",
                "content": user_input
            })

            messages.append({
                "role": "assistant",
                "content": reply
            })

            continue

        # NEWS / LIVE SEARCH REQUEST

        intent_start = time.perf_counter()

        intent = classify_intent(user_input)

        intent_time = time.perf_counter() - intent_start

        print(
            f"\n[TIMING] Intent classification: "
            f"{intent_time:.2f} seconds"
        )

        if intent == "WEB":

            search_query = user_input

            print(f"\nJARVIS: Searching for: {search_query}")

            search_start = time.perf_counter()

            web_results = search_web(search_query)

            search_time = time.perf_counter() - search_start

            print(
                f"\n[TIMING] Web search: "
                f"{search_time:.2f} seconds"
            )

            if (
                not web_results
                or web_results.startswith("Web search unavailable")
                or web_results == "No search results found."
            ):

                print(
                    "\nJARVIS: Sorry Sir, I couldn't retrieve "
                    "verified live information. Please try again shortly.\n"
                )

                continue

            message_content = (
                f"User's original question: {user_input}\n\n"
                f"Search query: {search_query}\n\n"
                f"Web search results:\n{web_results}\n\n"
                "Answer naturally using the results. "
                "Do not invent facts. "
                "Include relevant source URLs."
            )

        else:

            # NORMAL LOCAL AI CONVERSATION

            message_content = user_input

        messages.append({
            "role": "user",
            "content": message_content
        })

        ollama_start = time.perf_counter()

        reply = ask_ollama(messages[:1] + messages[-6:])

        ollama_time = time.perf_counter() - ollama_start

        print(
            f"\n[TIMING] Ollama response: "
            f"{ollama_time:.2f} seconds"
)

        print(f"\nJARVIS: {reply}\n")

        messages.append({
            "role": "assistant",
            "content": reply
        })

    except urllib.error.URLError as error:

        print(f"\nJARVIS: Connection error: {error}\n")

    except Exception as error:

        print(f"\nJARVIS ERROR: {error}\n")
