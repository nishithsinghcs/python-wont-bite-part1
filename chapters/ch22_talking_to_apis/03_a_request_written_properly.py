# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 4. A Request Written Properly

import requests


def fetch_json(url):
    """Fetch and decode JSON, treating any 2xx as success."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()    # raises on 4xx and 5xx, silent on 2xx
    except requests.exceptions.HTTPError as e:
        print("The server refused the request:", e)
        return None
    except requests.exceptions.RequestException as e:
        print("Could not reach the server:", e)
        return None

    try:
        return response.json()
    except ValueError:
        print("The response was not valid JSON.")
        return None
