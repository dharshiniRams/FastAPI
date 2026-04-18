from fastapi import FastAPI
from functools import lru_cache
import time

app = FastAPI()

@lru_cache(maxsize=100)
def expensive_operation(item_id: int):
    time.sleep(3)  
    return {
        "item_id": item_id,
        "data": f"Expensive data for item {item_id}"
    }

@app.get("/items/{item_id}")
def get_item(item_id: int):

    result = expensive_operation(item_id)

    return {
        "source": "lru_cache (memory)",
        "data": result
    }