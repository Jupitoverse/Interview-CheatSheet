# System Design – Flask/FastAPI Reference

---

## 1. Layered Architecture

```
Client → API Gateway / LB → App (Flask/FastAPI) → Service Layer → DB / Cache / Queue
```

**Q: Why layered?**  
A: Separation of concerns; testable; swappable (e.g. DB).

---

## 2. Components

| Layer | Role | Example |
|-------|------|---------|
| **API** | Routes, validation, auth | FastAPI router, Pydantic |
| **Service** | Business logic | UserService, OrderService |
| **Repository** | Data access | UserRepo, OrderRepo |
| **DB** | Persistence | PostgreSQL, MongoDB |
| **Cache** | Hot data | Redis |
| **Queue** | Async jobs | Celery, Kafka, SQS |

**Q: Service vs Repository?**  
A: Service = business logic; Repository = CRUD, DB access.

**Q: Why cache?**  
A: Reduce DB load; faster reads; Redis for sessions, hot keys.

---

## 3. Scalability

### 3.1 Horizontal
- Multiple app instances behind load balancer
- **Stateless**: No in-memory session; JWT or Redis session

**Q: Stateless API?**  
A: No server-side session; JWT or external store; any instance can serve.

### 3.2 DB
- Read replicas for read scaling
- Connection pooling (SQLAlchemy, etc.)
- Sharding for very large scale

### 3.3 Cache
- Redis for hot data
- Cache-aside or write-through

---

## 4. Auth

- **JWT**: Stateless; token in header
- **API Key**: Simple; per client
- **OAuth2**: Delegated; third-party login

**Q: JWT?**  
A: Signed token; stateless; contains claims; verify signature.

---

## 5. Rate Limiting

- **Token bucket** or **sliding window**
- **Redis** for distributed limit
- **Middleware** in FastAPI/Flask

**Q: Rate limiting?**  
A: Limit req/s per IP/key; token bucket; Redis for distributed.

---

## 6. Async Jobs

- **Celery** + Redis/RabbitMQ: Python tasks
- **Kafka**: Event streaming
- **SQS**: AWS queue

**Q: When queue?**  
A: Long-running; retries; decouple producer/consumer.

---

## 7. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | Layered architecture? | API → Service → Repository → DB |
| 2 | Stateless? | No session in app; JWT or Redis |
| 3 | Service vs Repository? | Logic vs data access |
| 4 | Rate limiting? | Limit req/s; Redis; token bucket |
| 5 | Why cache? | Reduce DB load; faster reads |
| 6 | JWT? | Stateless token; claims; verify signature |
| 7 | Horizontal scaling? | Multiple instances; LB |
| 8 | Read replica? | Scale reads; separate from writes |
| 9 | Queue? | Async; retries; decouple |
| 10 | Connection pooling? | Reuse DB connections; efficient |
