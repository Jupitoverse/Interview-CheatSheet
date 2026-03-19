# FastAPI – Interview-Ready Code Snippets

from fastapi import FastAPI, Query, Path, Depends, HTTPException
from pydantic import BaseModel

app = FastAPI()

# --- Model ---
class UserCreate(BaseModel):
    name: str
    email: str

# --- Route + validation ---
@app.get("/api/users")
def list_users(limit: int = Query(10, le=100), offset: int = Query(0, ge=0)):
    return {"data": [], "total": 0}

@app.post("/api/users", status_code=201)
def create_user(user: UserCreate):
    return {"id": 1, **user.model_dump()}

@app.get("/api/users/{user_id}")
def get_user(user_id: int = Path(..., ge=1)):
    if user_id > 100:
        raise HTTPException(404, "Not found")
    return {"id": user_id, "name": "John"}

# --- Depends (DI) ---
def get_db(): ...
@app.get("/items")
def items(db = Depends(get_db)):
    return db.query()
