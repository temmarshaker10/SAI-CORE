# SAI Core - API Gateway v2
from fastapi import FastAPI
from pydantic import BaseModel
from memory_store import MemoryStore

app = FastAPI(title="SAI Core API", version="0.2.0")
memory = MemoryStore()

class MemoryInput(BaseModel):
    text: str
    source: str = "user"

class QueryInput(BaseModel):
    query: str

@app.get("/")
def status():
    return {
        "status": "SAI Core يعمل",
        "version": "0.2.0",
        "memories": memory.count()
    }

@app.post("/remember")
def remember(data: MemoryInput):
    entry_id = memory.remember(data.text, data.source)
    return {
        "status": "تم الحفظ",
        "id": entry_id,
        "total": memory.count()
    }

@app.post("/think")
def think(data: QueryInput):
    results = memory.recall(data.query)
    return {
        "query": data.query,
        "results": results
    }

@app.get("/memory/all")
def get_all():
    return {"total": memory.count(), "data": memory.all()}