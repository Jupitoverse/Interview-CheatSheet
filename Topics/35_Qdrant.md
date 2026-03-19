# Qdrant – Interview Guide

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Qdrant | Vector DB; HNSW; payload filtering; open-source |
| Payload | Metadata with vectors; filter at query time |
| HNSW | Approximate nearest neighbor index |

---

## Top 15 Interview Q&A

Q1: What is Qdrant?
> "Vector database for similarity search. Payload filtering, HNSW. Open-source and Qdrant Cloud."

Q2: Qdrant vs ChromaDB?
> "Qdrant: filtering, production scale. ChromaDB: embedded, prototyping."

Q3: What is payload?
> "Metadata stored with each vector. Filter at query time, e.g. by category or date."

Q4: HNSW?
> "Graph-based ANN index. Fast approximate search; tunable recall."

Q5: When use Qdrant over Pinecone?
> "Self-hosted; filtering; full control. Pinecone for managed, no ops."

Q6: Filtering?
> "Condition on payload: must, should. Combine with vector search."

Q7: Qdrant vs pgvector?
> "Qdrant: dedicated vector DB. pgvector: Postgres extension; SQL + vectors."

Q8–Q15: Upsert, scroll vs search, RAG use case, etc.

---

## Key Talking Points

- Qdrant: vector DB with payload filtering.
- Payload: metadata; filter at query.
- HNSW: fast ANN.
- Good for RAG with metadata filters.
