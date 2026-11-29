# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# Your Turn â€” 2. Decide what to do with a status code

def what_to_do(code):
    if 200 <= code < 300:
        return "use it"
    if 400 <= code < 500:
        return "fix your request"
    if 500 <= code < 600:
        return "retry later"
    return "unknown"

for code in (200, 404, 503, 302):
    print(code, "->", what_to_do(code))
