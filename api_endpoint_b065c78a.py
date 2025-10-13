from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, Dict

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

@app.post("/items/")
async def create_item(item: Item):
    """
    Accepts a POST request with an Item object in the request body.
    Returns the received item with an ID.
    """
    # Simulate creating an item and assigning an ID
    item_dict = item.dict()
    item_dict["id"] = 12345
    return item_dict

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
