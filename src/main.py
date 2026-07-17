from fastapi import FastAPI, HTTPException
from scraper import scrape_jobs, jobs

app = FastAPI()

scrape_jobs()

@app.get("/items")
def get_items():
    return jobs

@app.get("/item/{item_id}")
def get_item(item_id: int):
    for item in jobs:
        if item["id"] == item_id:
            return item

    raise HTTPException(status_code=404, detail="item not found")

@app.post("/refresh")
def refresh():
    return scrape_jobs()

@app.get("/stats")
def stats():
    return {"total_items": len(jobs)}
