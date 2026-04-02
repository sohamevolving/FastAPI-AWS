from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, Optional
import uuid

app = FastAPI(
    title="In-Memory Store API",
    description="A lightweight FastAPI service that stores and retrieves JSON data in memory.",
    version="1.0.0"
)

# In-memory dictionary store
store: dict[str, Any] = {}


# ---------- Models ----------

class Item(BaseModel):
    key: Optional[str] = None  # optional; auto-generated if omitted
    value: Any


class ItemResponse(BaseModel):
    key: str
    value: Any


# ---------- Routes ----------

@app.get("/", tags=["Health"])
def root():
    """Health check."""
    return {"status": "ok", "message": "In-Memory Store API is running"}


@app.post("/store", response_model=ItemResponse, status_code=201, tags=["Store"])
def store_item(item: Item):
    """Store a key-value pair in memory.

    - If `key` is omitted, a UUID is auto-generated.
    - If the key already exists, its value is overwritten.
    """
    key = item.key or str(uuid.uuid4())
    store[key] = item.value
    return {"key": key, "value": store[key]}


@app.get("/store", tags=["Store"])
def list_all():
    """Return the entire in-memory store as JSON."""
    return store


@app.get("/store/{key}", response_model=ItemResponse, tags=["Store"])
def get_item(key: str):
    """Retrieve a single item by key."""
    if key not in store:
        raise HTTPException(status_code=404, detail=f"Key '{key}' not found")
    return {"key": key, "value": store[key]}


@app.delete("/store/{key}", tags=["Store"])
def delete_item(key: str):
    """Delete an item by key."""
    if key not in store:
        raise HTTPException(status_code=404, detail=f"Key '{key}' not found")
    del store[key]
    return {"message": f"Key '{key}' deleted successfully"}


@app.delete("/store", tags=["Store"])
def clear_store():
    """Wipe the entire in-memory store."""
    store.clear()
    return {"message": "Store cleared"}