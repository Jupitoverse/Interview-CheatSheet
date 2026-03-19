# LLM / Gen AI Use Cases in Project – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| STAR | Situation, Task, Action, Result |
| RAG | Embed, retrieve, context, LLM |
| LangGraph | Graph + state; multi-step, branching |
| Hybrid search | Vector + BM25 |
| Human-in-loop | Approve before critical actions |

---

## Top 50 Interview Q&A – LLM/Gen AI Use Cases in Project

Q1: What is the STAR format for interviews?
> "Situation: context and problem. Task: your role and goal. Action: what you built—tech, design, decisions. Result: metrics, impact, learnings. Use for 'Tell me about a project' questions."

Q2: How do you describe a RAG project in STAR?
> "S: Support needed faster resolution; large KB, manual search slow. T: Build RAG to answer from KB. A: ChromaDB, hybrid search, chunking 512/overlap 10%, FastAPI, LLM X. R: X% faster resolution, Y tickets/day automated."

Q3: How do you describe an agentic project in STAR?
> "S: DBAs overwhelmed; slow query diagnosis manual. T: Agent that diagnoses and suggests fixes. A: LangGraph, tools wrap get_slow_queries, run_explain, apply_index; interrupt before execute. R: Faster diagnosis; human-approved changes."

Q4: What RAG components would you mention?
> "Embedding model (sentence-transformers or OpenAI). Vector store (ChromaDB, Pinecone, pgvector). Chunking (size, overlap, strategy). Retriever (top-K, hybrid). LLM for generation. Optional: re-ranker."

Q5: Why RAG for support tickets?
> "Ground answers in KB—reduce hallucination. Scale—KB is large; LLM can't hold it all. Updatable—add docs without retraining. Citation—show sources. Improves resolution time and consistency."

Q6: What is hybrid search and why use it?
> "Combine vector (semantic) and keyword (BM25). Vector catches 'server down' vs 'outage'; BM25 catches exact terms. RRF or weighted fusion. Better recall than either alone. Use when queries have both semantic and exact match needs."

Q7: What chunk size would you use and why?
> "256–512 tokens typical. Small: precise retrieval, may lose context. Large: more context, noisier. Overlap 10–20% at boundaries. Tune on your data—evaluate retrieval quality."

Q8: LangGraph vs LangChain for agents?
> "LangChain: chains, AgentExecutor. LangGraph: StateGraph, explicit nodes/edges, cycles, conditional routing, interrupt. Use LangGraph when you need control—multi-step, human-in-loop, custom flow."

Q9: How do you wrap APIs as tools?
> "Define tool: name, description, JSON schema for args. Implementation calls your Flask/FastAPI/Java API. Return result as string or dict. Agent receives ToolMessage. Use Pydantic for schema."

Q10: What metrics for RAG?
> "Retrieval: hit rate, MRR, NDCG. Generation: faithfulness to context, relevance to question. End-to-end: resolution time, user satisfaction, latency. A/B test vs baseline."

Q11: What is Amdocs LLM?
> "Enterprise LLM option; on-prem or private cloud. For regulated industries; data stays in-house. Integrate via API similar to OpenAI. Mention when discussing enterprise constraints."

Q12: How do you handle RAG for internal docs?
> "Chunk docs; embed; store in vector DB. Query: embed user question; retrieve top-K; build context; prompt LLM. Consider access control—filter by user/group. Re-index on doc updates."

Q13: What is the rebill email agent flow?
> "Fetch emails (exchangelib) → parse → extract rebill info → store (SQLite). LangGraph for orchestration. Daily delta ingestion. Tools: fetch_emails, parse_email, store_record. Automated pipeline."

Q14: What tech stack for RAG?
> "Embeddings: sentence-transformers or OpenAI. Vector: ChromaDB (dev), Pinecone/pgvector (prod). Framework: LangChain or custom. API: FastAPI. LLM: OpenAI, Claude, Ollama, Amdocs. Optional: re-ranker (Cohere)."

Q15: What tech stack for agents?
> "LangGraph or LangChain. LLM with tool calling (OpenAI, Claude). Tools wrap your APIs. Checkpointer for memory. FastAPI for HTTP. Optional: N8N for workflow integration."

Q16: How do you handle LLM rate limits?
> "Queue requests; retry with backoff. Use smaller model for high volume. Cache responses for repeated queries. Batch where possible. Consider multiple API keys or load balance."

Q17: How do you evaluate RAG quality?
> "Retrieval: relevance of top-K (human or LLM judge). Generation: faithfulness (does it use context?), relevance (does it answer?). End-to-end: correctness on test set. User feedback in production."

Q18: What is the difference between RAG and fine-tuning?
> "RAG: inject context at inference; no training; update by changing docs. Fine-tuning: update weights; needs data; changes behavior. RAG for knowledge; fine-tuning for style/format/domain behavior. Often combine both."

Q19: How do you handle long documents in RAG?
> "Chunk; embed chunks; retrieve top-K. For very long: map-reduce (summarize chunks, then final summary) or hierarchical retrieval. Re-rank if needed. Consider chunk size vs context window."

Q20: What is re-ranking and when to use?
> "Second-stage: take top-N from vector search; re-score with heavier model (e.g. cross-encoder). Improves precision. Use when recall is good but precision matters. Trade-off: latency vs quality."

Q21: How do you cite sources in RAG?
> "Return chunk IDs or doc references with the answer. In prompt: ask model to cite. Or: include metadata in chunks; return with retrieval. Format: [1], [2] linking to sources. User can verify."

Q22: How do you handle multi-turn RAG?
> "Maintain conversation history. Query: current question + context from history. Or: generate search query from conversation (query rewrite). Retrieve; generate with full context. Memory: checkpointer or summary."

Q23: What is query expansion for RAG?
> "Generate multiple query variants; retrieve for each; merge results (RRF). Catches different phrasings. Improves recall. Cost: more embedding and search calls. Use when recall is critical."

Q24: How do you secure RAG (internal data)?
> "Access control: filter retrieval by user/group. Don't leak in logs. Use private embeddings/LLM if needed. Audit access. Encrypt at rest and in transit. Consider data residency."

Q25: How do you productionize RAG?
> "Index pipeline: ingest, chunk, embed, store. API: query → embed → search → prompt → generate. Caching, rate limiting, monitoring. Version index and prompts. A/B test. Fallback when retrieval empty."

Q26: What is ticket categorization with LLM?
> "Classify ticket into category (intent, priority, product). Use LLM for zero-shot or few-shot. Or fine-tune small model. Integrate with ticketing (Jira, ServiceNow). Metric: accuracy, agreement with human."

Q27: What is SR Analyzer?
> "Ticket categorization or analysis. Ollama/OpenAI, LangChain. Automated routing, tagging, or summarization. Reduces manual triage. STAR: S: manual categorization slow. T: automate. A: LLM + LangChain. R: X% automated."

Q28: What is Orionverse Agent?
> "Example: RAG for ticket resolution. ChromaDB, hybrid search, Amdocs LLM, FastAPI. Answers from KB. Integrates with ticketing. STAR format for interview."

Q29: How do you handle LLM hallucination in production?
> "RAG to ground. Lower temperature. Instruct: say 'I don't know' when unsure. Validate critical outputs. Human review for high-stakes. Collect feedback; retrain or improve prompts."

Q30: How do you choose an LLM for a project?
> "Consider: capability (complexity of task), latency, cost, data privacy (on-prem vs API), tool support. Prototype with GPT-4/Claude; consider smaller/cheaper for production. Benchmark on your use case."

Q31: What is prompt engineering for RAG?
> "System: role, format, 'use only context.' User: context + question. Structure: delimit context, be explicit. Few-shot if needed. Iterate on prompts; A/B test. Keep concise to save tokens."

Q32: How do you handle empty retrieval?
> "Fallback: 'No relevant documents found'; suggest rephrasing. Or: use general knowledge with disclaimer. Don't hallucinate from nothing. Log for analysis—maybe chunking or query issue."

Q33: What is the difference between semantic and keyword search?
> "Semantic: meaning—'outage' matches 'service down.' Keyword: exact terms—BM25, TF-IDF. Hybrid combines both. Semantic needs embeddings; keyword is fast, no model."

Q34: How do you implement feedback loop for RAG?
> "Collect: thumbs up/down, corrections. Use to improve: chunking, retrieval, prompts. Retrain or fine-tune if enough data. A/B test changes. Balance automation and human input."

Q35: What is document ingestion pipeline?
> "Fetch docs (API, crawl, upload) → parse (PDF, HTML, etc.) → chunk → embed → store in vector DB. Incremental: detect new/changed; re-process. Schedule or event-driven."

Q36: How do you handle PDF parsing?
> "PyMuPDF, pdfplumber, Unstructured, or Docling. Extract text; preserve structure (sections). Handle tables, images. Chunk by section or sliding window. Consider OCR for scanned PDFs."

Q37: What is the role of embeddings in RAG?
> "Encode query and docs to vectors. Similarity search finds relevant chunks. Same model for both. Quality of embeddings affects retrieval. Choose by domain, language, latency."

Q38: How do you handle multilingual RAG?
> "Multilingual embeddings (e.g. paraphrase-multilingual). Or: translate query to doc language. Chunk and embed per language or mixed. Test in target languages."

Q39: What is streaming in RAG?
> "Stream LLM tokens as generated. Retrieval is fast; generation is slow. Show partial answer. Or: stream retrieval progress, then generation. Improves perceived latency."

Q40: How do you cost-optimize RAG?
> "Smaller embedding model. Fewer chunks (top-K). Cache frequent queries. Shorter prompts. Smaller LLM where sufficient. Monitor cost per query. Batch embedding if bulk indexing."

Q41: What is the difference between RAG and semantic search?
> "Semantic search: retrieve similar content. RAG: retrieve + generate answer. RAG uses retrieval as input to LLM. Semantic search is retrieval only. RAG adds generation step."

Q42: How do you handle conflicting info in retrieved chunks?
> "Re-ranker can help. Or: instruct LLM to reconcile or state uncertainty. Return multiple sources; let user decide. Improve chunking to avoid fragmentation."

Q43: What is agentic RAG?
> "RAG as tool. Agent decides when to search; can refine query; can do multiple searches; synthesizes. More flexible than single-shot RAG. Use for complex, multi-step questions."

Q44: How do you demo a Gen AI project?
> "Show: input → retrieval (optional) → output. Highlight: grounding, citation, latency. Discuss: evaluation, limitations, production considerations. Prepare for 'what would you improve?'"

Q45: What challenges did you face in RAG/agent project?
> "Example: retrieval quality—solved with hybrid search, chunk tuning. Hallucination—solved with RAG grounding, lower temp. Latency—caching, smaller model. Be specific; show problem-solving."

Q46: How do you measure project success?
> "Quantitative: resolution time, accuracy, automation rate, latency. Qualitative: user satisfaction, support team feedback. Compare to baseline (before Gen AI). Set targets; track over time."

Q47: What would you improve in your project?
> "Better retrieval (re-ranker, query expansion). Fine-tuning for domain. More evaluation. Observability. Cost optimization. Human-in-loop refinement. Be honest; show growth mindset."

Q48: How do you explain tech choices to non-technical stakeholders?
> "Focus on outcomes: faster, cheaper, better. Avoid jargon. Use analogies. Show metrics. Demo. Emphasize risk mitigation (human-in-loop, testing)."

Q49: What is the role of FastAPI/Flask in Gen AI projects?
> "API layer. Receives requests; calls RAG/agent pipeline; returns response. Handles auth, rate limiting, logging. Async for streaming. Integrates with frontend, other services."

Q50: How do you stay updated on Gen AI?
> "Papers (arXiv), blogs (Anthropic, OpenAI), conferences, Twitter/LinkedIn, hands-on projects. Follow LangChain, Hugging Face releases. Experiment with new models and techniques."

---

## Key Talking Points

- STAR: Situation, Task, Action, Result.
- RAG: embeddings, vector store, chunking, retrieval, LLM.
- Agents: LangGraph, tools, interrupt, human-in-loop.
- Metrics: retrieval quality, faithfulness, latency, user satisfaction.
- Tech: ChromaDB, Pinecone, LangChain, FastAPI, OpenAI/Claude.
