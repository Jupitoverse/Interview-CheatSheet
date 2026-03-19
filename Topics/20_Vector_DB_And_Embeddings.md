# Vector Database & Embeddings – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Embedding | Dense vector for semantic meaning |
| Cosine vs dot product | Same ranking if normalized |
| HNSW | Graph-based ANN; fast, approximate |
| Hybrid search | Vector + BM25; RRF fusion |
| pgvector | Postgres extension for vectors |

---

## Top 55 Interview Q&A – Vector DB & Embeddings

Q1: What is an embedding?
> "Dense vector (e.g. 384–1536 dims) representing semantic meaning of text. Similar texts → similar vectors. Enables semantic search. Trained so that 'car' and 'automobile' are close in vector space."

Q2: Embedding vs one-hot?
> "One-hot: sparse; dimension = vocab size; no similarity between words. Embedding: dense; low dim; captures similarity. Embeddings are learned; one-hot is fixed."

Q3: Same embedding model for query and docs?
> "Yes. Query and documents must use the same model. Encodes both to same space. Different models → different spaces → meaningless similarity."

Q4: What is the embedding dimension?
> "Length of vector. 384 (MiniLM), 768 (BERT), 1536 (OpenAI). Higher: more expressive, more storage/compute. Lower: faster, cheaper. Choose by quality and constraints."

Q5: What embedding models do you know?
> "sentence-transformers: all-MiniLM-L6-v2 (384), all-mpnet (768). OpenAI: text-embedding-ada-002 (1536). Cohere, BGE, E5. Open for self-host; API for managed."

Q6: When use sentence-transformers vs OpenAI?
> "sentence-transformers: free, local, no API cost; good quality. OpenAI: managed; multilingual; pay per token. Use local when possible; API for scale or multilingual."

Q7: What is semantic similarity?
> "Meaning-based. 'Server down' and 'outage' are similar. Embeddings capture this. Cosine or dot product between vectors. Enables search beyond keywords."

Q8: What is cosine similarity?
> "Angle between vectors. cos(a,b) = (a·b)/(||a|| ||b||). Range [-1,1]. 1 = same direction; 0 = orthogonal. Ignores magnitude. Standard for text embeddings."

Q9: Cosine vs dot product?
> "For normalized vectors, dot product = cosine. Dot product is faster (one op). Many vector DBs use dot product on normalized vectors. Same ranking."

Q10: What is L2 distance?
> "Euclidean: ||a - b||. Smaller = more similar (for normalized vectors). Some indexes use L2. For normalized vectors, L2² ∝ (1 - cosine); same ranking."

Q11: What is a vector database?
> "Store vectors; support similarity search. ANN (approximate nearest neighbor) for scale. Filter by metadata. Designed for high-dim, high-volume. Examples: Pinecone, Qdrant, ChromaDB, pgvector."

Q12: Why not use a normal DB for vectors?
> "Normal DB: exact match, range queries. Vector search: find top-K similar. Needs ANN index (HNSW, IVF). Normal DB can do brute force but doesn't scale. Vector DB is optimized."

Q13: What is ChromaDB?
> "Embedded vector DB. Python-first. Easy setup; good for prototyping. Persists to disk. No separate server. Use for dev, small deployments."

Q14: What is Pinecone?
> "Managed vector DB. Cloud; scalable. No infra. Pay per usage. Use for production when you want managed. Good performance and reliability."

Q15: What is pgvector?
> "Postgres extension. Add vector column; similarity search. SQL + vectors in one DB. Use when you already have Postgres. Simpler ops; single stack."

Q16: What is Qdrant?
> "Vector DB. Filtering, payload. Rust. Self-host or cloud. Good for filtering + vector. HNSW index. Used in production."

Q17: What is Weaviate?
> "Vector DB. Hybrid search (vector + keyword). GraphQL API. Modules for embeddings, etc. Self-host or cloud. Use when you want hybrid and GraphQL."

Q18: What is FAISS?
> "Facebook AI Similarity Search. In-memory ANN. Fast. Use for research, batch, or when data fits in memory. Not a full DB—no persistence, filtering limited."

Q19: When use pgvector vs dedicated vector DB?
> "pgvector: already on Postgres; simpler; SQL. Dedicated: higher scale; more features (e.g. Pinecone, Qdrant). Start pgvector; move if needed."

Q20: What is HNSW?
> "Hierarchical Navigable Small World. Graph-based ANN. Fast approximate search. Tunable recall vs speed. Used by many vector DBs."

Q21: HNSW vs IVF?
> "HNSW: graph; good recall; moderate build time. IVF: cluster; faster build; may need more probes for recall. Both approximate. HNSW common for vectors."

Q22: ANN vs exact search?
> "Exact: brute force; guaranteed correct; O(n). ANN: approximate; faster O(log n); may miss some. Tune for recall/speed. ANN standard for large scale."

Q23: What is hybrid search?
> "Combine vector (semantic) and keyword (BM25). Vector catches meaning; keyword catches exact terms. Fuse with RRF or weighted sum. Better recall."

Q24: What is RRF?
> "Reciprocal Rank Fusion. Combine rankings: score = Σ 1/(k + rank). k typically 60. Ranking-based; no need to normalize scores. Simple, effective."

Q25: What is BM25?
> "Keyword ranking. TF-IDF variant. Term frequency, doc length normalization. Standard for keyword search. Use with vector for hybrid."

Q26: How do you choose chunk size?
> "256–512 tokens typical. Small: precise retrieval, may lose context. Large: more context, noisier. Overlap 10–20%. Tune on your data."

Q27: What is chunk overlap?
> "Adjacent chunks share tokens. Prevents boundary loss. Last 50 of chunk 1 = first 50 of chunk 2. Trade-off: redundancy vs continuity."

Q28: What chunking strategies?
> "Fixed size (sliding window). By sentence/paragraph. Recursive character (LangChain). Semantic (embed, split at similarity drop). Depends on doc type."

Q29: How do you index documents?
> "Parse → chunk → embed each chunk → store (id, vector, metadata) in vector DB. Batch embed for efficiency. Incremental: detect new/changed; re-index."

Q30: What metadata to store?
> "Source doc ID, chunk index, title, date, access control. Filter at query time (e.g. by user, date). Store only what you need for filtering and display."

Q31: How do you handle updates?
> "Delete old chunks; re-embed; insert new. Or: version chunks; filter by version. Incremental indexing for new docs. Consider cost of re-embedding."

Q32: How do you filter with vector search?
> "Metadata filters: category=X, date>Y. Pre-filter or post-filter. Pre: filter before vector search (may miss). Post: filter after (slower). Depends on DB and selectivity."

Q33: What is the retriever?
> "Component that takes query, returns relevant docs/chunks. Encodes query; searches vector DB; applies filters; returns top-K. Part of RAG pipeline."

Q34: What is top-K?
> "Return K most similar results. Tune: higher K = more recall, more noise. Typical 5–20 for RAG. Re-ranker may use larger K."

Q35: What is re-ranking?
> "Second stage. Take top-N from vector search; re-score with cross-encoder or other model. Improves precision. Use when recall is good but precision matters."

Q36: What is a cross-encoder?
> "Takes query and passage together; outputs relevance score. More accurate than bi-encoder (embed separately) but slower. Use for re-ranking."

Q37: What is MMR?
> "Maximal Marginal Relevance. Diversity in results. Balance relevance and diversity. Avoid redundant chunks. Use when top-K is too similar."

Q38: How do you evaluate retrieval?
> "Hit rate: is relevant doc in top-K? MRR: mean reciprocal rank of first relevant. NDCG: ranked relevance. Human eval on sample. Compare retrievers."

Q39: What is recall vs precision in retrieval?
> "Recall: of relevant docs, how many retrieved? Precision: of retrieved, how many relevant? RAG often optimizes recall (get everything) then re-rank for precision."

Q40: How do you handle multi-lingual?
> "Multilingual embedding model (e.g. paraphrase-multilingual). Embed in same space. Query in any language. Test in target languages."

Q41: How do you reduce embedding cost?
> "Batch embed. Cache embeddings. Smaller model. Re-use when doc unchanged. Local model vs API. Quantize if self-host."

Q42: What is embedding caching?
> "Cache embeddings for unchanged docs. Hash content; skip if exists. Reduces API or compute cost. Important for large corpuses."

Q43: How do you handle very large corpora?
> "Sharding, distributed vector DB (Milvus). Or partition by metadata (e.g. by tenant). Approximate search. Consider scaling limits of chosen DB."

Q44: What is a namespace (Pinecone)?
> "Logical partition within index. Separate collections. Use for multi-tenant or different doc types. Query within namespace."

Q45: What is the difference between upsert and insert?
> "Insert: add new; fail if exists. Upsert: add or update by ID. Use upsert for idempotent indexing—re-run without duplicates."

Q46: How do you delete vectors?
> "By ID. Vector DB supports delete. Re-index: delete old, insert new. Or soft-delete with metadata filter."

Q47: What is vector compression?
> "Quantize (e.g. 8-bit). Reduce storage and speed up. Slight quality loss. Some DBs support. Use when size/speed critical."

Q48: What is the difference between dense and sparse?
> "Dense: embedding; continuous values. Sparse: TF-IDF, BM25; most dims zero. Hybrid: dense + sparse. Sparse for keyword; dense for semantic."

Q49: How do you debug retrieval?
> "Log query, top-K results, scores. Inspect for relevance. Vary K, chunk size, model. Compare with baseline. Human eval sample."

Q50: How do you productionize vector search?
> "Choose DB (pgvector, Pinecone, etc.). Index pipeline: ingest, chunk, embed, upsert. API: embed query, search, return. Monitor latency, recall. Version index."

Q51: What is the role of the embedding model in RAG?
> "Encodes query and chunks. Quality of embeddings affects retrieval. Domain-specific models can help. Same model for both. Critical component."

Q52: How do you handle out-of-domain queries?
> "Return low-confidence or 'no results.' Don't hallucinate. Optional: fallback to general search. Log for analysis. Improve chunking or coverage."

Q53: What is late interaction (ColBERT)?
> "Encode separately; compare at token level (max-sim). Better than single-vector for some tasks. More storage and compute. Use when precision critical."

Q54: What is DPR?
> "Dense Passage Retrieval. Train bi-encoder on (question, positive, negatives). Task-specific embeddings. Better than generic for QA when you have labels. Requires training."

Q55: How do you choose a vector DB?
> "Scale, features (filtering, hybrid), ops (managed vs self-host), cost, ecosystem. Start simple (ChromaDB, pgvector); scale to Pinecone, Qdrant, etc. when needed."

---

## Key Talking Points

- Embedding: dense vector; semantic similarity.
- Vector DB: ANN index (HNSW); filter by metadata.
- Hybrid: vector + BM25; RRF fusion.
- Chunk: 256–512 tokens; overlap 10–20%.
- ChromaDB (dev), Pinecone (prod), pgvector (Postgres).
