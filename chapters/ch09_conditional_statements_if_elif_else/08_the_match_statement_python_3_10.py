# Python Won't Bite, Part 1
# Chapter 9: Conditional Statements (if / elif / else)
# 8. The match Statement (Python 3.10+)

status_code = 404

match status_code:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case 500:
        print("Server Error")
    case _:
        print("Unknown status")


# Expected output:
#   Not Found
