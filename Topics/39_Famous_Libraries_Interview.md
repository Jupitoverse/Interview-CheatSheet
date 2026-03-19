# Famous Libraries – What Have You Used? (Interview Answers)

---

## Purpose

Use this file to answer: **"What libraries have you used?"** for Python, LangChain, LangGraph, and related stacks. Structure answers by domain and give concrete examples.

---

## Python Libraries

### Data & ML
| Library | Use | Example Answer |
|---------|-----|----------------|
| **pandas** | DataFrame; ETL; analysis | "Data manipulation, cleaning, groupby, merge. Used for preprocessing before model training." |
| **numpy** | Arrays; numerical ops | "Array ops, reshaping, aggregation. Base for many ML libs." |
| **scikit-learn** | ML; preprocessing; pipelines | "train_test_split, StandardScaler, RandomForest, Pipeline. For classification, regression." |
| **PyTorch** | Deep learning | "nn.Module, DataLoader, training loop. For custom models, fine-tuning." |
| **transformers** | NLP; BERT; LLMs | "AutoModel, AutoTokenizer, pipeline. For embeddings, NER, QA." |
| **sentence-transformers** | Embeddings | "SentenceTransformer for RAG; encode query and docs." |
| **langchain** | LLM orchestration | "Chains, retrievers, tools. RAG with ChromaDB; agents." |
| **langgraph** | Stateful workflows | "StateGraph, nodes, conditional edges. Agent loops, human-in-loop." |
| **chromadb** | Vector DB | "Store embeddings; similarity search for RAG." |
| **openai** | OpenAI API | "Chat completions, embeddings. RAG, chatbots." |
| **anthropic** | Claude API | "messages.create; tool use; long context." |

### Backend & API
| Library | Use | Example Answer |
|---------|-----|----------------|
| **Flask** | Web API | "REST endpoints; blueprints; CORS. Used for internal APIs." |
| **FastAPI** | Async API | "Pydantic validation; Depends; auto docs. Preferred for new services." |
| **requests** | HTTP client | "GET, POST; handle responses. Call external APIs." |
| **httpx** | Async HTTP | "Async requests; same API as requests. For async FastAPI." |
| **pydantic** | Validation | "Request/response models; type validation. With FastAPI." |
| **sqlalchemy** | ORM | "Models; sessions; migrations. PostgreSQL, MySQL." |

### Data & Storage
| Library | Use | Example Answer |
|---------|-----|----------------|
| **redis** | Cache; session | "Cache embeddings; session store; rate limiting." |
| **pymongo** | MongoDB | "Document CRUD; aggregation. For flexible schema." |
| **psycopg2** | PostgreSQL | "Raw SQL; connection pooling. When not using ORM." |
| **celery** | Async tasks | "Background jobs; scheduled tasks. With Redis broker." |

### DevOps & Infra
| Library | Use | Example Answer |
|---------|-----|----------------|
| **boto3** | AWS | "S3, EC2, CloudWatch. Deploy, logs, storage." |
| **docker** | Containers | "Build images; run containers. Local dev; CI." |
| **pytest** | Testing | "Unit tests; fixtures; parametrize. CI pipeline." |
| **black, ruff** | Linting/format | "Format code; lint. Pre-commit; CI." |

---

## LangChain Libraries

| Package | Use | Example Answer |
|---------|-----|----------------|
| **langchain** | Core chains, prompts | "PromptTemplate; LCEL (pipe); RetrievalQA." |
| **langchain-openai** | OpenAI integration | "ChatOpenAI; embeddings. For RAG and agents." |
| **langchain-community** | Integrations | "Chroma, doc loaders, tools. Vector stores, PDF loaders." |
| **langchain-core** | Base abstractions | "Runnable; messages; output parsers." |
| **langchain-text-splitters** | Chunking | "RecursiveCharacterTextSplitter; by token." |
| **langgraph** | Stateful graphs | "StateGraph; add_node; add_conditional_edges; interrupt." |

### When Asked "LangChain?"

> "I use LangChain for RAG and agents. RetrievalQA with ChromaDB and OpenAI. LCEL for composition. LangGraph for multi-step flows with state and human-in-loop. Doc loaders, text splitters, output parsers."

---

## LangGraph Libraries

| Concept | Use | Example Answer |
|---------|-----|----------------|
| **StateGraph** | Graph definition | "Define state schema; add nodes; edges." |
| **add_node, add_edge** | Structure | "Nodes are functions; edges define flow." |
| **add_conditional_edges** | Branching | "Route by intent or result. Tool vs end." |
| **interrupt_before/after** | Human-in-loop | "Pause before book_flight; wait for approval." |
| **checkpointer** | Persistence | "Memory across turns; resume." |
| **ToolNode** | Execute tools | "Bind tools to model; ToolNode runs them." |

### When Asked "LangGraph?"

> "LangGraph for agentic flows. StateGraph with nodes and conditional edges. Tools via bind_tools and ToolNode. Human-in-loop with interrupt_before. Checkpointer for conversation memory. Used for flight booking, DBA agent, email agent."

---

## RAG Stack (Example Answer)

> "For RAG I use: sentence-transformers or OpenAI for embeddings, ChromaDB or Pinecone for vector store, LangChain RetrievalQA or custom chain, RecursiveCharacterTextSplitter for chunking, OpenAI or Claude for generation. Sometimes hybrid search with BM25 + vector."

---

## Agent Stack (Example Answer)

> "For agents: LangGraph StateGraph, OpenAI/Claude with bind_tools, custom tools (search, API wrappers), interrupt_before for human approval on critical actions, checkpointer for memory. Tools defined with @tool decorator or function schema."

---

## Quick "What Libraries?" Cheat Sheet

**Python**: pandas, numpy, scikit-learn, PyTorch, transformers, sentence-transformers, FastAPI, pytest

**LangChain**: langchain, langchain-openai, langchain-community, langchain-text-splitters, RetrievalQA, LCEL

**LangGraph**: langgraph, StateGraph, add_node, add_conditional_edges, interrupt_before, ToolNode, checkpointer

**Vector DB**: chromadb, pinecone (client)

**LLM**: openai, anthropic, ollama (local)

**Data**: pandas, sqlalchemy, redis, pymongo

---

## Key Talking Points

- Be specific: name the library and what you used it for.
- Give a one-line use case: "ChromaDB for RAG vector store."
- Stack narrative: "RAG with LangChain + ChromaDB + OpenAI."
- Agents: "LangGraph + tools + interrupt for human-in-loop."
