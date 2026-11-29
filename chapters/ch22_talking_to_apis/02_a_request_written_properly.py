# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 4. A Request Written Properly

import requests

def fetch_sales(url):
    """Fetch JSON from an API, returning None if anything goes wrong."""
    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.Timeout:
        print("The server took too long to answer.")
        return None
    except requests.exceptions.RequestException as e:
        print("Could not reach the server:", e)
        return None

    if response.status_code != 200:
        print(f"Server returned {response.status_code}")
        return None

    try:
        return response.json()
    except ValueError:
        print("The response was not valid JSON.")
        return None
