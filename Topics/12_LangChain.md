# LangChain – Interview Guide (45+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| LCEL | LangChain Expression Language; pipe composition |
| Runnable | Interface: invoke, stream, batch |
| RetrievalQA | RAG chain: retriever + LLM |
| Tool | Callable with schema for agent |

---

## Top 50 Interview Q&A – LangChain

Q1: What is LangChain and when do you use it?
> "LangChain is a framework for building LLM applications. It provides chains, retrievers, tools, memory, and integrations (vector stores, LLMs, document loaders). I use it when I need RAG, tool-calling agents, or reusable prompt/retriever components without wiring everything from scratch. Speeds development and keeps patterns consistent."

Q2: What is LCEL (LangChain Expression Language)?
> "A way to compose runnables with the pipe operator: prompt | llm | output_parser. Makes chains streamable, batchable, and async-capable. Instead of Chain classes, you pipe components. Clean, declarative, and each step is a Runnable with invoke, stream, batch."

Q3: What is a Runnable?
> "The core interface in LangChain. Has invoke(input), stream(input), batch(inputs). Chains and models implement it. Enables consistent API, composition, and automatic async support. You can invoke a chain the same way you invoke an LLM."

Q4: How do you build a RAG pipeline with LangChain?
> "Create a vector store (ChromaDB, etc.) from documents. Get retriever: vectorstore.as_retriever(search_kwargs={'k':5}). Use RetrievalQA.from_chain_type(llm, retriever) or build a chain: prompt | llm. The prompt includes placeholders for context and question. Invoke with query."

Q5: What is RetrievalQA?
> "A chain that combines retrieval and generation. You provide an LLM and retriever. For a query, it retrieves docs, injects them into a prompt template, and calls the LLM. Returns the answer. Can customize the prompt and return source docs."

Q6: What is the difference between VectorStore and Retriever?
> "VectorStore stores and indexes documents (add_documents, similarity_search). Retriever is an interface that takes a query and returns documents—vectorstore.as_retriever() wraps the store. Chains use Retriever, not VectorStore directly."

Q7: How do you add documents to a vector store?
> "vectorstore.add_documents(docs). Documents are LangChain Document objects with page_content and metadata. You can add_texts or add_embeddings for lower-level control. ChromaDB, Pinecone, etc. persist after add."

Q8: What document loaders have you used?
> "PDF: PyPDFLoader, UnstructuredPDFLoader. Web: WebBaseLoader. CSV: CSVLoader. Directory: DirectoryLoader. Doc loaders return Document objects. I choose by format and need for structure (tables, etc.)."

Q9: What is RecursiveCharacterTextSplitter?
> "Splits text by trying separators in order: \\n\\n, \\n, space. Keeps chunks under chunk_size; uses chunk_overlap for continuity. Default in LangChain for general text. Good for mixed content."

Q10: How do you choose chunk size and overlap?
> "Chunk size: 256–512 tokens for most RAG. Smaller for precise retrieval; larger for more context. Overlap: 10–20% to avoid cutting mid-sentence. I test with real queries—if answers are cut off, increase size or overlap."

Q11: What is a PromptTemplate?
> "Parameterized prompt: PromptTemplate.from_template('Answer based on: {context}\\nQuestion: {question}'). format(context=..., question=...). Keeps prompts reusable and versionable. Can load from file or hub."

Q12: What is an OutputParser?
> "Parses LLM output into structure. JsonOutputParser for JSON. PydanticOutputParser for Pydantic models. CommaSeparatedListOutputParser for lists. Handles retry logic when output is malformed. Use in chain: chain | parser."

Q13: What is a LangChain Tool?
> "A callable with a name and description. Use @tool decorator or inherit BaseTool. The LLM sees name and description to decide when to call. Used in agents. Schema comes from function signature (or explicit args_schema)."

Q14: How does the LLM use tools?
> "You bind tools to the LLM (llm.bind_tools([tool1, tool2])). The model returns tool_calls in the response. You execute them and pass results back as ToolMessage. The agent loop continues until the model returns a final answer."

Q15: What is an Agent?
> "An LLM that can call tools. It receives a goal, decides which tool to use and with what input, gets the result, and repeats until done or max steps. ReAct and tool-calling are common patterns. LangChain has AgentExecutor to run the loop."

Q16: What is AgentExecutor?
> "Runs the agent loop: call LLM → if tool_calls, execute tools → append ToolMessage → call LLM again. Handles max_iterations, early stopping, error handling. Returns final answer. You pass agent (LLM + tools) and tools."

Q17: What is bind_tools?
> "Attaches tool schemas to the LLM. llm.bind_tools(tools) returns a runnable that, when invoked, includes tool definitions in the API call. The model can then return structured tool_calls. Used with OpenAI, Anthropic, etc."

Q18: What is memory in LangChain?
> "Stores conversation or context across turns. BufferMemory keeps last K messages. ConversationBufferWindowMemory is a sliding window. SummaryMemory summarizes older messages. Injected into the prompt so the LLM has history."

Q19: When do you use memory?
> "Multi-turn chat—user asks follow-ups. Need previous messages in context. Choose type by cost (summary uses fewer tokens) and need for recency (buffer keeps recent). For RAG over long docs, sometimes skip memory and rely on retrieval."

Q20: LangChain vs custom RAG—when to use which?
> "LangChain: faster to prototype; built-in integrations; consistent patterns; good for teams. Custom: full control; fewer dependencies; when you need very specific behavior (e.g. custom retrieval, caching). I use LangChain for most RAG; custom when we hit limits."

Q21: How do you stream a response?
> "chain.stream(input) returns an iterator of chunks. For LLM, each chunk is a token or message delta. Use for chat UIs. chain.invoke is blocking; stream gives incremental output."

Q22: What is RunnablePassthrough?
> "Passes input through unchanged. Use in LCEL when you need to pass extra data: RunnablePassthrough.assign(context=retriever) adds context to the input. Combines multiple data sources into one payload."

Q23: How do you handle errors in a chain?
> "Try/except around invoke. Some components have retry (e.g. OutputParser). Use fallbacks: chain.with_fallbacks([backup_chain]). Log and monitor. Return structured error to user. Don't let raw exceptions propagate."

Q24: What is a callback in LangChain?
> "Hooks into chain execution. on_llm_start, on_llm_end, on_chain_end, etc. Use for logging, tracing, cost tracking. Set callbacks in invoke: chain.invoke(input, config={'callbacks':[handler]})"

Q25: What is LangSmith?
> "LangChain's tracing platform. Set LANGSMITH_TRACING=true and API key. Traces are auto-captured—inputs, outputs, latency, token usage. Useful for debugging and optimizing chains. Can run self-hosted."

Q26: How do you use multiple retrievers?
> "Use EnsembleRetriever to combine (e.g. vector + keyword). Or run retrievers in parallel and merge (RRF). Or use a router to pick retriever by query type. Depends on use case."

Q27: What is RAG-Fusion or hypothetical document embeddings?
> "Techniques to improve retrieval. HyDE: generate a hypothetical answer, embed it, search. RAG-Fusion: generate multiple query variations, search each, merge. Can improve recall for complex queries."

Q28: How do you implement document QA with sources?
> "RetrievalQA can return source_documents. Or use create_retrieval_chain and include docs in output. Format: answer + list of (content, metadata). Show sources in UI for transparency."

Q29: What is the difference between ChatPromptTemplate and PromptTemplate?
> "ChatPromptTemplate uses message roles: SystemMessage, HumanMessage, AIMessage. For chat models. PromptTemplate is single string. Chat models expect message list; use ChatPromptTemplate for proper formatting."

Q30: How do you use OpenAI with LangChain?
> "from langchain_openai import ChatOpenAI, OpenAIEmbeddings. llm = ChatOpenAI(model='gpt-4', temperature=0). embeddings = OpenAIEmbeddings(). Set OPENAI_API_KEY in env. Same pattern for other providers."

Q31: How do you switch LLM providers?
> "Swap the model: ChatOpenAI, ChatAnthropic, ChatOllama. Same interface—invoke, stream. Use environment variables for API keys. Abstraction lets you A/B test or fallback."

Q32: What is the Hub?
> "LangChain Hub hosts prompts and chains. pull('lc://prompts/...') loads. Push with push. Enables sharing and versioning prompts across team. Useful for prompt management."

Q33: How do you implement an agent with custom tools?
> "Define tools with @tool or BaseTool. Create agent: create_tool_calling_agent(llm, tools, prompt). Wrap in AgentExecutor. Tools can call APIs, run queries, etc. Agent decides when to call."

Q34: What is the ReAct pattern?
> "Reasoning + Acting. Model outputs Thought, Action, Observation in a loop. Thought: reason about next step. Action: tool name and input. Observation: tool result. Repeat until Final Answer. Combines reasoning traces with tool use."

Q35: How do you prevent an agent from looping forever?
> "Set max_iterations in AgentExecutor. Use timeout. Design tools to return clear terminal state. Add a node that detects 'done' and stops. Monitor and alert on high iteration count."

Q36: What is create_react_agent?
> "Creates an agent that uses ReAct format. You provide LLM, tools, prompt. The prompt instructs the model to output Thought/Action/Observation. AgentExecutor runs it. Alternative to native tool calling."

Q37: How do you add retry logic to an LLM call?
> "ChatOpenAI has built-in retry. Or wrap in retry decorator. For output parsing, many parsers retry with feedback on parse failure. Set max_retries in model config."

Q38: What is a chain for structured output?
> "chain = prompt | llm | PydanticOutputParser. The parser expects the LLM to return valid JSON/Pydantic. Use get_format_instructions() in prompt. Parse and validate on output."

Q39: How do you implement multi-query retrieval?
> "Generate multiple queries from the original (e.g. with an LLM). Run retriever for each. Merge and deduplicate results (e.g. RRF). Improves recall for ambiguous queries."

Q40: What is document loader metadata?
> "Loaders can add metadata: source, page, etc. Preserved in Document. Used for filtering, citation, chunk IDs. Customize in loader or add in a transform step."

Q41: How do you implement streaming in a RAG chain?
> "chain.stream() streams the final output. For RAG, retrieval is blocking; streaming starts after retrieval. To stream tokens as they're generated, use stream with the underlying LLM."

Q42: What is the difference between chain and runnable sequence?
> "Legacy Chain has run, apply. Runnable sequence (prompt | llm) is LCEL. Prefer runnables—streaming, batch, async. Chains are still supported but LCEL is the modern approach."

Q43: How do you handle rate limits?
> "Use exponential backoff in retries. Batch requests where possible. Cache responses. Use async with semaphore to limit concurrency. Some LangChain integrations have built-in backoff."

Q44: What is RunnableWithMessageHistory?
> "Wraps a runnable to add conversation history. Uses a checkpointer or store for persistence. Injects history into the prompt. For multi-turn chat with memory across sessions."

Q45: How do you evaluate a RAG chain?
> "Retrieval: relevance of retrieved docs (manual or LLM-as-judge). Generation: faithfulness to context, answer relevance. Use LangChain evaluation docs or custom metrics. Run on a test set of Q&A pairs."

Q46: What is the difference between invoke and batch?
> "invoke: single input, single output. batch: list of inputs, list of outputs. batch can be more efficient (e.g. shared model load). Use batch for bulk processing."

Q47: How do you pass config (e.g. callbacks) to a chain?
> "chain.invoke(input, config={'callbacks': [cb], 'run_name': 'my_run'}). Config flows through the entire chain. Use for tracing, metadata, secrets."

Q48: What is RunnableLambda?
> "Wraps a plain function as a Runnable. Use for custom logic in a chain: lambda x: {...} as a runnable. Integrates with invoke, stream. Good for transforms between LLM and retriever."

Q49: How do you implement a custom retriever?
> "Subclass BaseRetriever, implement _get_relevant_documents(query). Return list of Documents. Can wrap any retrieval logic (API, hybrid search). Use in RetrievalQA or chains."

Q50: What would you improve in a LangChain RAG pipeline?
> "Add re-ranking for better precision. Tune chunk size and overlap. Use hybrid search if keyword helps. Cache embeddings and frequent queries. Monitor latency and cost. Add eval pipeline. Consider query transformation for complex questions."

---

## Key Talking Points

- LCEL: prompt | llm | parser. Runnable interface.
- RAG: retriever + prompt + LLM. RetrievalQA or custom chain.
- Tools: @tool, bind_tools. Agent = LLM + tools + loop.
- Memory: buffer, summary, window. For multi-turn.
- LangSmith for tracing. Use fallbacks and retries in production.
