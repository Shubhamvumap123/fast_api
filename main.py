from fastapi import FastAPI
from pydantic import BaseModel

# Create the FastAPI application instance
app = FastAPI(
    title="My First API",
    description="Learning FastAPI step by step",
    version="1.0.0"
)

# Simple model
class Item(BaseModel):
    name: str
    price: float

# GET endpoint — returns a JSON response
@app.get("/")
async def root():
    return {"message": "Hello, FastAPI! 🚀"}

# GET with path parameter
@app.get("/items/{item_id}")
async def get_item(item_id: int):
    return {"id": item_id, "name": "Sample Item"}

# POST endpoint — receives JSON body
@app.post("/items", status_code=201)
async def create_item(item: Item):
    return {"created": item, "id": 1}