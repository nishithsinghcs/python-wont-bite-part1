# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# Your Turn â€” 1. Make a response safe to use

import json

for body in ['{"ok": true}', "<html>502 Bad Gateway</html>"]:
    try:
        data = json.loads(body)
        print("parsed:", data)
    except ValueError:
        print("not JSON - the server probably returned an error page")
