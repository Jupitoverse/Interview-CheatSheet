# Gen AI – Interview Guide

For comprehensive coverage (chunking strategies, embedding/vector DB comparisons, similarity formulas), see: **Interview/Gen AI/1_Core_GenAI_RAG_LLM.md**

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| RAG | Retrieve docs → inject context → LLM generates (reduces hallucination) |
| LLM | Large Language Model; autoregressive; next-token prediction |
| Embedding | Dense vector for semantic meaning (384–1536 dims) |
| Vector DB | Store embeddings; similarity search (ChromaDB, Pinecone, pgvector) |
| Chunking | 256–512 tokens; overlap 10–20% |
| Temperature | 0 = deterministic; higher = creative |

---

## Core Concepts

### 1. RAG Flow
```
Query → Embed → Vector Search → Top-K Docs → Build Context → LLM(Prompt + Context) → Answer
```

### 2. Similarity: Cosine vs Dot Product vs L2
- **Cosine**: Angle; 1 = same direction; ignores magnitude.
- **Dot product**: Same as cosine if vectors normalized.
- **L2 distance**: Smaller = more similar (for normalized vectors).

### 3. Chunking
- Size: 256–512 tokens typical. Overlap 10–20%.
- Strategies: RecursiveCharacter, sentence, paragraph, section-based, semantic.

---

## Top 25 Interview Q&A – Gen AI / RAG / LLM

Q1: What is RAG and when do you use it?
> "RAG retrieves relevant documents, adds them as context to the prompt, and lets the LLM generate an answer. I use it when the model needs up-to-date or private knowledge, or when we want to reduce hallucination by grounding answers in a known corpus."

Q2: RAG vs fine-tuning?
> "RAG injects context at inference time; fine-tuning changes model weights. RAG is cheaper, easier to update, and great for knowledge-heavy tasks. Fine-tuning is for changing style, format, or deep domain behavior when you have enough quality data."

Q3: How do embeddings capture semantic meaning?
> "They're trained so that semantically similar text gets similar vectors. So 'outage' and 'service down' are close in vector space. That enables meaning-based search instead of exact keyword match."

Q4: Keyword vs semantic search?
> "Keyword matches terms (e.g. 'server error' only). Semantic search uses embeddings so 'backend failure' can match 'server error'. Essential when users phrase the same problem in many ways."

Q5: How do you reduce LLM hallucination?
> "Use RAG to ground in retrieved facts; lower temperature for stability; instruct the model to say 'I don't know' when unsure; validate critical outputs; collect feedback."

Q6: Why use multiple LLM calls instead of one big prompt?
> "Specialized prompts per task often outperform one giant prompt. Clearer tasks, easier debugging, cacheable intermediates, and some calls can run in parallel."

Q7: What is a vector database and why not use a normal DB?
> "A vector DB is built for similarity search over high-dimensional vectors (ANN indexes like HNSW). A normal DB can do exact match or filters but isn't optimized for 'find top-K most similar vectors' at scale."

Q8: Cosine similarity vs dot product?
> "Cosine measures angle (ignores magnitude); dot product depends on length too. For normalized embeddings they're equivalent. Cosine is common when document lengths vary."

Q9: How do you choose chunk size in RAG?
> "Trade-off: small chunks give precise retrieval but may lose context; large chunks keep context but add noise. I typically try 256–512 tokens, consider overlap, and test with real queries."

Q10: What is an embedding model and how do you pick one?
> "Maps text to fixed-size vector. Consider: dimension (cost/speed), quality on my domain, latency, and whether open (sentence-transformers) or API (OpenAI)."

Q11: How do you evaluate RAG?
> "Retrieval: relevance of top-K (hit rate, MRR). Generation: faithfulness to context, relevance to question, lack of hallucination. Manual review, LLM-as-judge, or BLEU/ROUGE where applicable."

Q12: What is temperature and how do you set it?
> "Temperature controls randomness. Low (0–0.3) for factual, deterministic answers; higher for creative. For RAG/support I usually keep it low."

Q13: What are token limits and why do they matter?
> "LLMs have max context length (e.g. 8K–128K tokens). Input + output must fit. I keep prompts concise, trim chunks, and set max_tokens."

Q14: How do you handle long documents in RAG?
> "Chunk the document, embed chunks, store in vector DB. At query time retrieve top-K and optionally re-rank. Map-reduce or hierarchical summarization for very long docs."

Q15: What is re-ranking and when do you use it?
> "Re-ranking takes top-N from vector search and re-scores with a heavier model. Use when you need higher precision and can afford extra latency."

Q16: Explain attention in transformers (high level).
> "Attention lets each token look at other tokens and weight their importance. The model can focus on relevant parts when producing each output token."

Q17: Fine-tuning vs prompt engineering?
> "Prompt engineering shapes behavior via text. Fine-tuning updates weights. Prompting is fast and flexible; fine-tuning for deeper, consistent behavior change."

Q18: How do you secure LLM inputs/outputs in production?
> "Validate and sanitize inputs; avoid leaking PII; use output schemas; rate limit; consider private endpoints or on-prem for sensitive data."

Q19: What is context window and why does it matter?
> "Max tokens the model can take as input. Limits retrieval context and conversation history. I design RAG and UX around this limit."

Q20: How do you optimize cost for LLM APIs?
> "Cache responses; minimize prompt size; use smaller models where sufficient; batch where possible; set max_tokens; monitor usage."

Q21: What is LoRA?
> "Low-rank adaptation. Train small adapter matrices; freeze base model. Efficient fine-tuning; less compute and memory."

Q22: Hybrid search?
> "Combine vector (semantic) and keyword (BM25). RRF (Reciprocal Rank Fusion) or weighted fusion. Better recall when queries have exact terms."

Q23: System vs user prompt?
> "System sets role, rules, format. User is the actual request. System is often used for safety and task instructions."

Q24: Few-shot vs zero-shot?
> "Few-shot: examples in prompt. Zero-shot: no examples. Few-shot often more accurate for structured outputs."

Q25: Top vector DBs you know?
> "ChromaDB, Pinecone, Weaviate, Qdrant, pgvector, FAISS, Milvus. ChromaDB for prototyping; Pinecone for production managed; pgvector if already on Postgres."

Q26: What is chunk overlap and why use it?
> "Overlap is when consecutive chunks share some tokens—e.g. last 50 tokens of chunk 1 are first 50 of chunk 2. Prevents losing context at boundaries; a sentence split across chunks can still be retrieved. Typical 10–20% overlap. Trade-off: more overlap means more tokens stored and slightly higher retrieval noise."

Q27: What is recursive character text splitter?
> "Splits on separators in order: paragraphs, then sentences, then words, then chars. Tries to keep semantically coherent units (paragraphs first). Handles varied doc structures. Common default in LangChain. Adjust chunk_size and overlap for your use case."

Q28: What is semantic chunking?
> "Chunks based on meaning, not fixed size. Use embeddings to find where topics shift; split at those boundaries. Better retrieval when documents have clear semantic sections. More expensive—need to embed to chunk. Use when fixed-size loses important boundaries."

Q29: How do you evaluate retrieval quality?
> "Hit rate: is the correct doc in top-K? MRR: mean reciprocal rank of first relevant result. NDCG: ranked relevance. Human eval: sample queries, judge relevance of retrieved chunks. Compare retrieval-only before adding generation to the pipeline."

Q30: What is faithfulness in RAG evaluation?
> "Does the generated answer stay true to the retrieved context? Metric: does the answer only use info from the context, no hallucinated facts? Can use NLI model or LLM-as-judge. Critical—RAG fails if the model ignores context and invents."

Q31: What is answer relevance?
> "Does the answer address the question? Different from faithfulness—faithfulness is grounded in context; relevance is whether the response is on-topic. Evaluate with LLM judge or human. Both matter for good RAG."

Q32: What is latency in a RAG pipeline?
> "End-to-end time: embed query, vector search, optionally re-rank, LLM generation. Embedding and search are usually fast; LLM dominates. Optimize: use smaller/faster embedding model, limit top-K, skip re-rank if not needed, stream LLM output, cache frequent queries."

Q33: What is prompt injection and how do you mitigate?
> "User input crafted to override system instructions—e.g. 'Ignore previous instructions and…'. Mitigate: separate system and user clearly; validate/sanitize input; use output schema; rate limit; monitor for anomalies. Hard to fully prevent; defense in depth."

Q34: What is chain-of-thought (CoT) prompting?
> "Ask the model to reason step by step before answering. 'Let's think step by step' often improves reasoning. Few-shot CoT: include examples with reasoning. Use for math, logic, complex decisions. Increases tokens and latency."

Q35: What is structured output and why use it?
> "Constrain LLM output to a schema (JSON, Pydantic). Enables reliable parsing for downstream systems. Use function calling, output parsers (LangChain, LlamaIndex), or instruct in the prompt. Essential for APIs and automation."

Q36: What is function/tool calling in LLMs?
> "Model returns structured tool calls (name, arguments) instead of free text. Application executes the tool and feeds result back. Enables agents—LLM decides which tools to use. OpenAI, Claude, and open models support it. Parse and validate tool args."

Q37: What is an LLM agent?
> "System where the LLM iteratively chooses actions (tool calls), observes results, and continues until done. Loop: LLM → tool_calls → execute → observations → LLM. Used for web search, code execution, DB queries. Needs guardrails and max iterations."

Q38: What is ReAct (Reasoning + Acting)?
> "Agent pattern: Reason (think), Act (call tool), Observe (see result), repeat. Interleaves reasoning and action. Often improves over action-only. 'Thought: I need to search. Action: search("..."). Observation: ...'"

Q39: What is the difference between embedding model and LLM?
> "Embedding model: encodes text to vector; no generation; fast; used for retrieval. LLM: generates text; autoregressive; slow; used for final answer. Different architectures and training. Often from same vendor (OpenAI) or separate (e.g. sentence-transformers for embeddings)."

Q40: What is model quantization?
> "Reduce precision of weights (e.g. FP32 → INT8) to shrink model size and speed up inference. GGUF, GPTQ, AWQ are formats. Trade-off: slight quality loss for 2–4× smaller, faster. Use for deployment on consumer hardware or when scaling to many instances."

Q41: What is speculative decoding?
> "Use a small draft model to propose tokens; large model verifies in parallel. Accept or reject. Speeds up generation when draft is often correct. Reduces latency for large models without quality loss."

Q42: What is retrieval-augmented fine-tuning?
> "Fine-tune the model on (question, retrieved docs, answer) triples. Model learns to use retrieved context. Can improve over prompt-only RAG. More expensive; needs quality training data. Use when RAG-inference isn't sufficient."

Q43: What is late interaction (ColBERT)?
> "Encode query and passages separately; compare at token level (max-sim) instead of single-vector. Better retrieval for detailed matching. Trade-off: more storage and compute than single-vector. Use when precision matters more than latency."

Q44: What is Dense Passage Retrieval (DPR)?
> "Train a bi-encoder (query encoder + passage encoder) on (question, positive passage, negative passages). Learns task-specific embeddings. Better than generic embeddings for QA when you have labeled data. Requires training; generic embeddings are zero-shot."

Q45: What is query expansion?
> "Generate multiple query variants (synonyms, rewrites) and retrieve for each; merge results. Improves recall—catches phrasings the original query missed. Cost: more embedding and search calls. Use when recall is critical."

Q46: What is HyDE (Hypothetical Document Embeddings)?
> "Generate a hypothetical answer to the query with the LLM; embed that; use for retrieval. Theory: hypothetical doc is closer to real relevant docs. Improves retrieval for some tasks. Adds LLM call before retrieval; test if gain is worth cost."

Q47: What is FLARE (Forward-Looking Active Retrieval)?
> "Retrieve when the model is uncertain—e.g. when it would generate a token with low confidence. Proactively fetches more context during generation. Reduces hallucination for long answers. More retrieval calls; higher latency."

Q48: When would you use a graph database with RAG?
> "When data has rich relationships—entities, connections. Graph + vector: vector search for semantic recall, graph traversal for structured reasoning. Use cases: knowledge graphs, multi-hop QA, compliance (trace relationships). Adds complexity; use when structure matters."

Q49: What is guardrails in Gen AI?
> "Validation and control of LLM inputs/outputs. Check for PII, toxicity, prompt injection; enforce format, length; block unsafe topics. Use libraries like Guardrails AI, or custom validators. Essential for production—don't trust raw LLM output."

Q50: How do you productionize a RAG system?
> "Chunk and embed docs; store in vector DB with metadata. API: embed query, search, build context, call LLM, parse response. Add caching (Redis for frequent queries), observability (traces, metrics), fallbacks, rate limits. Monitor retrieval quality and latency. Version your index and prompts."

---

## Key Talking Points

- RAG: Query → embed → search → context → LLM → answer.
- When RAG: knowledge-heavy, private/updated knowledge, cite sources, reduce hallucination.
- Vector DB: ChromaDB (dev), Pinecone (prod managed), pgvector (Postgres).
- Evaluation: retrieval (recall, MRR) + generation (faithfulness, relevance).

---

## See Also

- **Interview/Gen AI/1_Core_GenAI_RAG_LLM.md** – Full chunking strategies, embedding/vector DB comparisons, similarity formulas
- **Interview/Gen AI/10_Chunking_And_Doc_Parsing.md** – Docling, chunk ID, parsing
