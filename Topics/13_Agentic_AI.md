# Agentic AI – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Agent | LLM that plans, acts with tools, observes, iterates |
| ReAct | Reason + Act; thought → action → observation loop |
| Tool calling | LLM returns structured tool_calls; system executes |
| Plan-and-execute | Plan upfront; execute steps |
| Human-in-loop | Pause before critical actions for approval |

---

## Top 55 Interview Q&A – Agentic AI

Q1: What is an AI agent?
> "An LLM-powered system that plans, acts (via tools), observes results, and iterates until the goal is reached. Unlike a chatbot, it uses external tools—search, API, database, code execution—and decides when and how to use them dynamically."

Q2: Agent vs chatbot?
> "Chatbot is mostly conversational—Q&A, chit-chat. Agent uses tools to act: search the web, query a DB, run code, call APIs. Agent has a goal and takes actions to achieve it. Chatbot responds; agent accomplishes."

Q3: Agent vs chain?
> "Chain has a fixed sequence: prompt → LLM → parse → next step. Agent decides which tools to call and when, based on observations. Agent is reactive and iterative; chain is predetermined."

Q4: What is the ReAct pattern?
> "Reasoning + Acting. Loop: Thought (reason about next step) → Action (choose tool and args) → Observation (tool result) → repeat until Final Answer. Combines explicit reasoning with tool use. Interpretable—you see the thought process."

Q5: Why ReAct?
> "Improves over action-only: reasoning helps plan and recover from errors. Interpretable—thoughts explain actions. Handles multi-step tasks; can backtrack when observation suggests different approach."

Q6: What is tool calling (function calling)?
> "LLM returns structured tool_calls: name and JSON args. System executes the tool, returns result as ToolMessage. LLM continues with observation. Native in OpenAI, Claude, etc. More reliable than parsing text."

Q7: Tool calling vs ReAct text format?
> "Both achieve same goal. Tool calling: structured API; model outputs name+args; no parsing. ReAct: text format 'Action: search(...)'; needs parsing. Tool calling is cleaner for production."

Q8: What is plan-and-execute?
> "Plan: break task into steps upfront. Execute: run each step (may use tools). Aggregate: combine results. More structured than ReAct; less flexible for exploration. Good when task is decomposable."

Q9: Plan-and-execute vs ReAct?
> "Plan-and-execute plans all steps first; efficient if plan is good. ReAct plans incrementally; adapts to observations. ReAct better when exploration or backtracking needed. Plan-and-execute for well-defined workflows."

Q10: What is a multi-agent system?
> "Multiple specialist agents. Supervisor or orchestrator routes tasks to the right agent. Agents can collaborate—pass results, debate. Use when tasks need different skills: researcher, coder, critic, writer."

Q11: When use multi-agent?
> "Complex tasks with distinct subtasks: research + code + review. Or when scaling—specialists are easier to train and debug. Trade-off: coordination overhead, latency, cost."

Q12: What is a supervisor pattern?
> "One node decides which specialist handles the task. Add conditional edges from supervisor; condition returns agent name. Each specialist is a subgraph or node. Central routing; specialists are modular."

Q13: What are the components of an agent?
> "LLM for reasoning and tool selection. Tools with name, description, schema. Memory: short-term (conversation), long-term (KB, preferences). Orchestration: loop logic (LangGraph, custom). Guardrails for safety."

Q14: How do you design a tool?
> "Clear name and description—LLM uses these to choose. Minimal, well-typed args. Idempotent when possible. Return structured, parseable output. Handle errors gracefully—return error message for agent to interpret."

Q15: What is agent memory?
> "Short-term: conversation history (messages). Long-term: knowledge base, user preferences, past results. Implement via checkpointer (LangGraph), vector store, or external DB. Agent retrieves relevant context."

Q16: How do you prevent infinite loops?
> "Max iterations cap—stop after N tool calls. Timeout—stop after T seconds. Terminal detection—route to END when agent says 'Task done' or similar. Budget—max tokens or cost. Combine several."

Q17: What is human-in-the-loop?
> "Pause the agent before critical actions. Human approves, edits, or rejects. Use interrupt_before in LangGraph. Essential for irreversible actions: send email, apply schema change, deploy, payment."

Q18: When is human-in-loop required?
> "Irreversible actions: send email, book flight, delete data, deploy. High-risk: schema changes, prod restarts. Regulatory: medical, legal. When error cost is high. User trust and compliance."

Q19: How do you handle tool failures?
> "Return error in ToolMessage—don't crash. Agent sees the error and can retry, try alternative, or explain to user. Wrap tool execution in try/except. Include useful error message for the LLM."

Q20: What is agent orchestration?
> "The loop: get LLM output → parse tool calls → execute → feed observations → repeat. Implement with LangGraph StateGraph, AgentExecutor, or custom loop. Manages state, routing, termination."

Q21: What is the agent loop?
> "1. Send messages (incl. tool results) to LLM. 2. LLM returns AIMessage (maybe with tool_calls). 3. If tool_calls: execute, append ToolMessages, go to 1. 4. Else: return final answer. Loop until no tools or max iterations."

Q22: What is tools_condition?
> "Function that checks last message. If it has tool_calls, return 'tools' (route to ToolNode). Else return '__end__'. Used in add_conditional_edges after agent node. Decides: continue tool loop or finish."

Q23: What is reflection or self-critique?
> "Agent evaluates its own output. Add critic step: 'Is this correct? Any issues?' Agent can revise. Improves quality; adds latency. Use for high-stakes outputs."

Q24: What is chain-of-thought in agents?
> "Agent reasons step by step before acting. 'I need to search for X, then...' Improves planning. Can be prompted or structured (ReAct thought). Helps with complex multi-step tasks."

Q25: What is tool use best practices?
> "Few, focused tools; clear descriptions. Validate and sanitize tool args before execution. Rate limit and timeout tools. Log tool calls for debugging. Don't expose dangerous ops without approval."

Q26: How do you evaluate an agent?
> "Task success: did it accomplish the goal? Efficiency: number of tool calls, tokens. Safety: no harmful actions. Latency: time to complete. Human eval on sample tasks; automated metrics where possible."

Q27: What is agent benchmarking?
> "Datasets: AgentBench, SWE-bench, WebArena. Evaluate on real tasks (code, web, QA). Metric: success rate, steps, cost. Compare agents and prompts. Ground truth often requires human judgment."

Q28: What is an agentic workflow?
> "End-to-end flow with agent at center. User request → agent plans → tools execute → agent synthesizes → response. May have human approval steps. Implement as graph with conditional routing."

Q29: What is the difference between agent and RAG?
> "RAG: retrieve docs, inject context, generate. No tools, no iteration. Agent: can use retrieval as one tool; also search, API, code. Agent is broader—RAG is a component or tool for an agent."

Q30: Can an agent use RAG?
> "Yes. RAG as a tool: agent calls 'search_docs(query)' which does vector search and returns top chunks. Agent uses result to answer or decide next step. Combines retrieval with reasoning and other tools."

Q31: What is an agent framework?
> "LangChain AgentExecutor, LangGraph, AutoGPT, CrewAI. Provide: tool binding, loop logic, memory. Simplify building agents. LangGraph gives full control over graph and state."

Q32: What is the role of the LLM in an agent?
> "Reasoning: plan, decide next step. Tool selection: which tool and what args. Synthesis: combine observations into final answer. Must support tool calling or parseable output. Quality of LLM affects agent quality."

Q33: What is prompt engineering for agents?
> "System prompt: define role, tools (names, descriptions), format. Instruct: 'Use tools when needed'; 'Think step by step'. Few-shot examples of tool use. Constrain output format. Critical for reliability."

Q34: What is an agentic application?
> "App where an agent performs tasks: customer support (search KB, create ticket), data analysis (query DB, plot), coding (edit files, run tests). User gives high-level goal; agent figures out steps."

Q35: What is autonomous vs semi-autonomous agent?
> "Autonomous: runs without human intervention; needs guardrails. Semi-autonomous: human approves critical steps. Most production agents are semi-autonomous for safety."

Q36: What is agent safety?
> "Guardrails: block harmful tool use, filter outputs. Human-in-loop for critical actions. Rate limits, timeouts. Audit logging. Don't expose dangerous tools (rm -rf, etc.) without controls."

Q37: What is tool schema?
> "JSON schema for tool args: name, type, description, required. LLM uses it to generate valid calls. OpenAPI-style. Enables validation before execution. Reduces errors."

Q38: What is streaming in agents?
> "Stream LLM tokens as they're generated. For tool calls, might buffer until complete. Balance: show progress vs. wait for tool result. Use stream_mode in LangGraph."

Q39: What is agent observability?
> "Log: prompts, tool calls, observations, final output. Trace: full graph execution. Metrics: latency, success rate, tool call distribution. Essential for debugging and monitoring."

Q40: What is an agentic coding assistant?
> "Agent that writes and edits code: read file, search docs, edit, run tests, fix errors. Tools: file read/write, terminal, web search. Examples: Cursor, Devin. Needs sandboxing for execution."

Q41: What is web browsing agent?
> "Agent that navigates the web: go to URL, click, fill form, extract content. Tools: browser automation. Use for research, booking, data extraction. Needs robust parsing and error handling."

Q42: What is a research agent?
> "Searches, reads, synthesizes. Tools: web search, PDF reader, summarizer. Output: report or answer with sources. Multi-step: search → read → summarize → cite. ReAct or plan-and-execute."

Q43: What is tool composition?
> "Agent uses output of one tool as input to another. E.g. search → get_page → extract. Natural in ReAct—observation feeds next thought. Ensure tools return parseable, useful format."

Q44: What is agent debuggability?
> "Thoughts and actions are visible—ReAct helps. Log full trajectory. Reproduce with same input. Unit test tools; integration test full flow. Use deterministic seed for LLM when debugging."

Q45: What is cost control for agents?
> "Limit max iterations. Set max_tokens. Use smaller/cheaper model where possible. Cache frequent tool results. Monitor spend per request. Budget alerts."

Q46: What is latency in agents?
> "Sum of: LLM calls + tool execution. Tool calls can be slow (API, search). Optimize: parallel tool calls when independent, faster tools, streaming. User feedback during long runs."

Q47: What is error recovery in agents?
> "Tool fails: return error; agent retries or tries alternative. LLM timeout: retry or fallback. Parse failure: ask LLM to fix format. Graceful degradation—partial answer better than crash."

Q48: What is agent personalization?
> "Long-term memory: user preferences, past interactions. Retrieve relevant history. Customize tool behavior or prompts per user. Improves relevance over time."

Q49: What is the future of agents?
> "More capable tools (browsers, code, APIs). Better planning and reflection. Multi-agent collaboration. Safer and more controllable. Hybrid: agents + traditional automation."

Q50: How would you design a customer support agent?
> "Tools: search_KB, create_ticket, get_order_status. RAG for KB. Human-in-loop before creating ticket or escalating. Memory for conversation context. Fallback to human when unsure. Metrics: resolution rate, escalation rate, CSAT."

Q51: How would you design a data analysis agent?
> "Tools: query_db, run_python, plot. User asks in natural language; agent writes and runs queries/scripts. Return tables and charts. Sandbox execution. Human approval before writing to DB."

Q52: What is the difference between agent and automation?
> "Automation: fixed rules, scripts. Agent: LLM decides; adapts to novel inputs. Agent handles 'what should I do?' Automation handles 'do this predefined thing.' Agent is more flexible; automation is more predictable."

Q53: What is agent testing?
> "Unit test tools in isolation. Integration test: mock LLM, verify tool sequence. Eval set: real tasks, measure success. Regression: ensure changes don't break known cases. Golden trajectories for comparison."

Q54: What is agent deployment?
> "API or chat interface. Async for long tasks—return job ID, poll or webhook. Queue for rate limiting. Scale: multiple workers; stateless with shared memory/checkpointer. Monitor and alert."

Q55: What libraries have you used for agents?
> "LangChain AgentExecutor for quick setup. LangGraph for custom graphs and control. OpenAI/Claude for tool calling. Custom loops when full control needed. Mention: tools, memory, human-in-loop, evaluation."

---

## Key Talking Points

- Agent: plans, acts, observes, iterates; uses tools.
- ReAct: thought → action → observation; interpretable.
- Tool calling: structured; clear schema; error handling.
- Human-in-loop: before irreversible actions.
- Prevent loops: max iterations, timeout, terminal detection.
- Evaluate: task success, efficiency, safety, latency.
