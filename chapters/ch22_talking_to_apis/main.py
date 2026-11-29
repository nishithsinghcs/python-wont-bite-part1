# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 10. The Other Side of the Wire

# main.py
from fastapi import FastAPI

app = FastAPI()

SALES = {"North": 48210.50, "South": 31905.75}


@app.get("/sales/{region}")
def sales(region: str):
    return {"region": region, "total": SALES.get(region, 0.0)}


# verify: module  (imported by other examples)
