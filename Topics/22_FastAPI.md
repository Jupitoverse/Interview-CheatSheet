# FastAPI – Detailed Interview Guide

---

## 1. Basics

### 1.1 Simple Endpoint
```python
from fastapi import FastAPI
app = FastAPI()

@app.get("/items/{item_id}")
async def get_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
```

**Q: Path vs Query?**  
A: Path = in URL `/items/1`; Query = `?q=val`; use Path(), Query() for validation.

### 1.2 Pydantic
- Request/response validation
- Type coercion; clear errors

```python
class Item(BaseModel):
    name: str
    price: float
    tags: list[str] = []
```

**Q: Pydantic?**  
A: Data validation; auto JSON serialization; type hints.

---

## 2. Dependency Injection

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()
```

**Q: Depends?**  
A: DI; inject DB, auth, etc.; reusable; automatic cleanup with yield.

**Q: yield in Depends?**  
A: Code after yield runs after request; for cleanup (close DB, etc.).

---

## 3. Validation

- **Path**: `item_id: int` or `Path(..., ge=1)`
- **Query**: `q: str = Query(None, min_length=1)`
- **Body**: Pydantic model

**Q: Path(ge=1)?**  
A: Path param ≥ 1; auto 422 if invalid.

---

## 4. Async

- `async def` for async endpoints
- Use async DB drivers, httpx for external calls
- Blocking code → run_in_executor or sync def in threadpool

**Q: async def vs def?**  
A: async = non-blocking; def = runs in threadpool; use async for I/O-bound.

---

## 5. OpenAPI / Docs

- Auto-generated at `/docs` (Swagger) and `/redoc`
- From route signatures and Pydantic models

**Q: Auto docs?**  
A: From type hints and Pydantic; /docs, /redoc, /openapi.json.

---

## 6. Response Model

```python
@app.get("/users", response_model=list[UserOut])
def get_users():
    return db.query(User).all()
```

- Excludes extra fields; validates output

---

## 7. BackgroundTasks

```python
@app.post("/send")
def send_email(background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email_task, "test@x.com")
    return {"status": "queued"}
```

**Q: BackgroundTasks?**  
A: Run after response; for email, logging; not for heavy/long jobs (use Celery).

---

## 8. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | Why FastAPI? | Async, auto docs, validation, performance |
| 2 | Depends? | Dependency injection; DB, auth |
| 3 | Pydantic? | Validation; request/response models |
| 4 | Path vs Query? | In URL vs ?param=val |
| 5 | async def? | Non-blocking; I/O-bound |
| 6 | Auto docs? | /docs from types and models |
| 7 | response_model? | Validate/filter output |
| 8 | BackgroundTasks? | Run after response; lightweight |
| 9 | yield in Depends? | Cleanup after request |
| 10 | FastAPI vs Flask? | Async, docs, validation vs simple |
