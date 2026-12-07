# Python Won't Bite, Part 1
# Chapter 20: Working in a Notebook
# 7. When to Leave the Notebook

# helpers.py would hold this
def clean_number(text):
    text = text.strip().replace(",", "")
    if text == "" or text.lower() in {"n/a", "na", "none", "-"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None

# the notebook would then just do:
# from helpers import clean_number
print(clean_number(" 1,200.50 "))


# Expected output:
#   1200.5
