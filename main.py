from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Item(BaseModel):
    item_id: int
    name: str
    description: str
    price: float
    tax: float = None
    
items: List[Item] = []

@app.get("/")
def read_items():
    return {"message": "Welcome to the FastAPI application!"}

@app.post("/items/")
def create_item(item: Item):
    items.append(item)
    return item

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    for index,item in enumerate(items):
        if index == item_id:
            items[index] = item
            return item
        
    return {"error": "Item not found"}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for index, item in enumerate(items):
        if index == item_id:
            deleted_item = items.pop(index)
            return {"message": "Item deleted", "item": deleted_item}
        
    return {"error": "Item not found"}

