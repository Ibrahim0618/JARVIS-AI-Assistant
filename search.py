
import html
import random
import re
import sqlite3
import time
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlencode

from ddgs import DDGS

def needs_web_search(query):

    keywords = [
        "who is", "what is", "when is", "where is",
        "latest", "current", "today", "news",
        "recent", "price", "stock", "update",
        "search", "find", "2026"
    ]

    query = query.lower()

    return any(word in query for word in keywords)

# SQLITE SEARCH CACHE

NORMAL_CACHE_TIME = 15 * 60
BREAKING_NEWS_CACHE_TIME = 2 * 60


def is_breaking_news(query):

    keywords = [
        "breaking news",
        "latest news",
        "live updates",
        "developing story",
        "just happened",
        "current incident",
        "latest incident"
    ]

    query = query.lower()

    return any(keyword in query for keyword in keywords)


def init_search_cache():

    conn = sqlite3.connect("jarvis_search_cache.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS search_cache (
            query TEXT PRIMARY KEY,
            results TEXT,
            timestamp REAL
        )
    """)

    conn.commit()
    conn.close()


def get_cached_results(query):

    conn = sqlite3.connect("jarvis_search_cache.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT results, timestamp FROM search_cache WHERE query = ?",
        (query.lower().strip(),)
    )

    result = cursor.fetchone()
    conn.close()

    if result:

        cached_results, timestamp = result

        if is_breaking_news(query):
            cache_duration = BREAKING_NEWS_CACHE_TIME
        else:
            cache_duration = NORMAL_CACHE_TIME

        if time.time() - timestamp < cache_duration:
            return cached_results

    return None


def save_search_results(query, results):

    conn = sqlite3.connect("jarvis_search_cache.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO search_cache
        (query, results, timestamp)
        VALUES (?, ?, ?)
    """, (query.lower().strip(), results, time.time()))

    conn.commit()
    conn.close()


def cleanup_search_cache():

    conn = sqlite3.connect("jarvis_search_cache.db")
    cursor = conn.cursor()

    current_time = time.time()

    cursor.execute("SELECT query, timestamp FROM search_cache")
    records = cursor.fetchall()

    for query, timestamp in records:

        if is_breaking_news(query):
            expiry = BREAKING_NEWS_CACHE_TIME
        else:
            expiry = NORMAL_CACHE_TIME

        if current_time - timestamp >= expiry:
            cursor.execute(
                "DELETE FROM search_cache WHERE query = ?",
                (query,)
            )

    conn.commit()
    conn.close()


# GOOGLE NEWS RSS

def is_news_query(query):

    keywords = [
        "news", "headline", "breaking",
        "latest developments", "recent developments",
        "current developments", "latest updates",
        "current events", "what happened today",
        "latest in", "recent in"
    ]

    query = query.lower()

    return any(keyword in query for keyword in keywords)


def get_google_news(query):

    try:
        params = urlencode({
            "q": query,
            "hl": "en-IN",
            "gl": "IN",
            "ceid": "IN:en"
        })

        rss_url = "https://news.google.com/rss/search?" + params

        request = urllib.request.Request(
            rss_url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=3) as response:
            rss_data = response.read()

        root = ET.fromstring(rss_data)
        items = root.findall("./channel/item")

        if not items:
            return None

        news_results = []

        for item in items[:5]:
            title = item.findtext("title", default="").strip()
            link = item.findtext("link", default="").strip()
            published = item.findtext("pubDate", default="").strip()

            source_element = item.find("source")
            source = (
                source_element.text.strip()
                if source_element is not None and source_element.text
                else "Unknown source"
            )

            description = item.findtext("description", default="").strip()
            description = html.unescape(description)
            description = re.sub(r"<[^>]+>", " ", description)
            description = re.sub(r"\s+", " ", description).strip()

            news_results.append(
                f"Title: {title}\n"
                f"Source: {source}\n"
                f"Published: {published}\n"
                f"URL: {link}\n"
                f"Summary: {description}"
            )

        return "\n\n".join(news_results) if news_results else None

    except Exception as error:
        print(f"\nJARVIS: Google News RSS fallback failed: {error}")
        return None


# DDGS NEWS SEARCH WITH SQLITE CACHE

last_search_time = 0


def search_web(query):

    global last_search_time

    total_start = time.perf_counter()

    # 1. Check SQLite cache first
    cached_results = get_cached_results(query)

    

    if cached_results:
        print("\nJARVIS: Using cached search results...")

        cache_time = time.perf_counter() - total_start
        print(f"\n[TIMING] Cache check: {cache_time:.2f} seconds")
        
        return cached_results

    # 2. Try Google News RSS first for news queries
    if is_news_query(query):

        print("\nJARVIS: Trying Google News RSS first...")

        news_results = get_google_news(query)

        if news_results:
            save_search_results(query, news_results)
            cleanup_search_cache()

            total_time = time.perf_counter() - total_start
            print(f"\n[TIMING] Total search time: {total_time:.2f} seconds")

            return news_results

    max_retries = 1 if is_news_query(query) else 2
    last_error = "No search results found."

    for attempt in range(max_retries):

        try:
            # 3. Request throttling
            current_time = time.time()
            elapsed = current_time - last_search_time

            if elapsed < 1:
                time.sleep(1 - elapsed)

            last_search_time = time.time()

            # 4. DDGS primary search
            print("\nJARVIS: Searching the web...")

            ddgs_start = time.perf_counter()

            results = DDGS(timeout=5).text(query, max_results=5)

            ddgs_time = time.perf_counter() - ddgs_start
            print(f"\n[TIMING] DDGS search: {ddgs_time:.2f} seconds")

            
            if not results:
                last_error = "No search results found."
                break

            search_data = []

            for item in results:
                search_data.append(
                    f"Title: {item.get('title', '')}\n"
                    f"URL: {item.get('href', '')}\n"
                    f"Content: {item.get('body', '')}"
                )

            formatted_results = "\n\n".join(search_data)

            # 5. Save DDGS results in SQLite
            save_search_results(query, formatted_results)
            cleanup_search_cache()

            total_time = time.perf_counter() - total_start
            print(f"\n[TIMING] Total search time: {total_time:.2f} seconds")

            return formatted_results

        except Exception as error:

            last_error = str(error)

            print(
                f"\nJARVIS: Search attempt "
                f"{attempt + 1} failed: {error}"
            )

            if attempt < max_retries - 1:

                wait_time = 1

                print(
                    f"JARVIS: Retrying in "
                    f"{wait_time:.1f} seconds..."
                )

                time.sleep(wait_time)

    # 6. Google News RSS fallback
    if is_news_query(query):

        print("\nJARVIS: Trying Google News RSS fallback...")

        rss_start = time.perf_counter()

        news_results = get_google_news(query)

        rss_time = time.perf_counter() - rss_start
        print(f"\n[TIMING] Google News RSS: {rss_time:.2f} seconds")



        if news_results:
            save_search_results(query, news_results)
            cleanup_search_cache()

            total_time = time.perf_counter() - total_start
            print(f"\n[TIMING] Total search time: {total_time:.2f} seconds")

            return news_results
        
    total_time = time.perf_counter() - total_start
    print(f"\n[TIMING] Total search time: {total_time:.2f} seconds")

    return f"Web search unavailable after 3 attempts: {last_error}"
