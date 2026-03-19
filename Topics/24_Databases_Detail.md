# Databases – Detailed Interview Guide

---

## 1. PostgreSQL

### 1.1 Features
- **ACID** transactions
- **JSONB** for semi-structured
- **Full-text search**
- **pgvector** for embeddings
- **Window functions**, CTEs, complex joins

**Q: PostgreSQL strengths?**  
A: ACID, complex queries, JSONB, full-text, pgvector, extensible.

**Q: JSONB vs JSON?**  
A: JSONB binary; indexed; faster query; JSON stores exact text.

### 1.2 Indexing
- B-tree (default), GIN (JSONB, full-text), GiST (geospatial)
- **EXPLAIN ANALYZE** for query plans

---

## 2. MongoDB

### 2.1 Document Model
- Collections of BSON documents
- Flexible schema; nested objects, arrays

**Q: MongoDB use case?**  
A: Flexible schema; nested docs; rapid iteration; aggregation pipeline.

**Q: Schema design?**  
A: Embed vs reference; embed for 1:1/few; reference for many, independent access.

### 2.2 Aggregation
- Pipeline: $match, $group, $lookup (join), $sort, $project

**Q: $lookup?**  
A: Left outer join; match docs from another collection.

---

## 3. Cassandra

### 3.1 Model
- **Wide-column**; partition key + clustering columns
- **Tunable consistency**: ONE, QUORUM, ALL
- No joins; denormalize

**Q: Cassandra strengths?**  
A: Write-heavy; geo-distributed; no SPOF; linear scale.

**Q: Partition key?**  
A: Determines node; design for even distribution; avoid hotspots.

---

## 4. Redis

### 4.1 Use Cases
- **Cache**: Reduce DB load
- **Session**: Store session data
- **Rate limiting**: Sliding window, counter
- **Pub/sub**: Message broker
- **Sorted sets**: Leaderboards, time-series

**Q: Redis data structures?**  
A: String, list, set, sorted set, hash, stream.

**Q: Redis vs Memcached?**  
A: Redis = more structures, persistence, pub/sub; Memcached = simple cache.

---

## 5. MySQL

- Relational; ACID
- InnoDB default; row-level locking
- Replication (master-slave); clustering

**Q: MySQL vs PostgreSQL?**  
A: Both solid; Postgres often for complex queries, JSONB; MySQL mature, wide adoption.

---

## 6. Couchbase

- Document (JSON); N1QL (SQL-like)
- Mobile sync; flexible schema
- Distributed; eventually consistent

**Q: Couchbase vs MongoDB?**  
A: Both document; Couchbase has N1QL, mobile sync; MongoDB has aggregation.

---

## 7. When to Use

| Need | DB |
|------|-----|
| ACID, complex queries | PostgreSQL, MySQL |
| Flexible schema, docs | MongoDB, Couchbase |
| Cache, session | Redis |
| Write-heavy, geo-distributed | Cassandra |
| Full-text + SQL | PostgreSQL |
| Vectors | pgvector, Pinecone, etc. |

---

## 8. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | Postgres vs MySQL? | Both relational; Postgres stronger for complex/JSON |
| 2 | MongoDB schema? | Embed vs reference; denormalize for read pattern |
| 3 | Cassandra partition key? | Determines node; even distribution |
| 4 | Redis use? | Cache, session, rate limit, pub/sub |
| 5 | JSONB vs JSON? | Binary, indexed vs exact text |
| 6 | $lookup? | MongoDB join in aggregation |
| 7 | Redis vs Memcached? | More features vs simple cache |
| 8 | ACID? | Atomicity, Consistency, Isolation, Durability |
| 9 | Eventual consistency? | Replicas converge; not immediate |
| 10 | When Cassandra? | Write-heavy, distributed, no joins |
