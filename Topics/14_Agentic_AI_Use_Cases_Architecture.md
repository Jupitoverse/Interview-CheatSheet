# Agentic AI Use Cases & Architecture – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Flight booking | intent → search → (interrupt) → book → confirm |
| Email agent | fetch → select → draft → (interrupt) → send |
| Agentic DBA | parse → diagnose → suggest → (interrupt) → execute |
| Auto-healer | metrics → diagnose → decide → (interrupt) → execute |
| Human-in-loop | Interrupt before irreversible actions |

---

## Top 50 Interview Q&A – Agentic AI Use Cases & Architecture

Q1: Describe a flight booking agent flow.
> "Intent → search_flights → interrupt for approval → book_flight → confirm. State: messages, origin, dest, date, search_results, selected_id. Tools: search_flights, book_flight. Human-in-loop before book—irreversible payment."

Q2: Why interrupt before book_flight?
> "Booking is irreversible—payment, confirmation. Human must approve selected flight and price. Without approval, agent could book wrong or expensive option. Interrupt_before in LangGraph; user confirms or edits."

Q3: What state do you need for flight booking?
> "messages (conversation), origin, dest, date (from intent), search_results (tool output), selected_flight_id (user or agent choice). Use TypedDict; add_messages for messages. Pass through graph nodes."

Q4: Describe an email read-and-reply agent.
> "Fetch emails → select_email → draft_reply → interrupt → send. Tools: list_emails, get_email, send_email. State: messages, email_list, selected_id, draft. Interrupt before send—human approves or edits draft."

Q5: Why interrupt before send in email agent?
> "Sending is irreversible. Human reviews draft for tone, correctness, attachments. Prevents sending wrong info or to wrong recipients. Common pattern for any outbound communication."

Q6: What is an Agentic DBA?
> "Agent that diagnoses DB issues and suggests fixes. Flow: parse intent → agent (ReAct) with tools → suggest_fix → interrupt → execute. Tools: get_slow_queries, run_explain, apply_index. Human approves before schema/index changes."

Q7: What tools does an Agentic DBA need?
> "get_slow_queries, get_order_status, run_explain, apply_index. Wrap existing Flask/Java APIs. Agent calls them; interprets results; proposes fix. Execute only after human approval. Avoid destructive ops without guardrails."

Q8: What is an auto-healer agent?
> "Monitors metrics, diagnoses issues, decides remediation. Flow: fetch_metrics → diagnose → decide → interrupt → execute. Tools: get_instance_metrics, restart_instance, scale_up/down. Interrupt before prod actions."

Q9: Why interrupt in auto-healer?
> "Restart and scale affect production. Human approves for critical systems. Or: auto-heal for non-prod; interrupt for prod. Configurable per environment. Reduces risk of cascading failures."

Q10: What architecture pattern for general agent?
> "ReAct loop: agent → tools_condition → ToolNode → agent. StateGraph with messages, task-specific fields. Add interrupt_before on critical nodes. Checkpointer for memory and resume."

Q11: When use plan-and-execute vs ReAct?
> "Plan-and-execute: task is decomposable; steps known. ReAct: exploration needed; adapt to observations. Flight booking: plan works (search then book). Research: ReAct better (search results guide next step)."

Q12: What is the router pattern?
> "Supervisor node routes to specialist subgraphs. Condition returns specialist name. E.g. intent router → flight_agent | hotel_agent | general_agent. Each specialist is a compiled graph. Enables modular, scalable design."

Q13: How do you design state for an agent?
> "messages (always, with add_messages reducer). Task-specific: search_results, selected_id, draft. Use TypedDict. Only add what nodes need. Reducers for lists (add_messages). Keep minimal—avoid bloating."

Q14: Tools as API wrappers?
> "Yes. Wrap Flask, REST, gRPC. Agent calls tool; tool calls your API. Keeps business logic in backend; agent is orchestrator. Return structured JSON for agent to parse."

Q15: How do you handle multi-step approval?
> "Multiple interrupt points. E.g. draft → interrupt (approve draft) → execute → interrupt (confirm sent). Or chain: step1 → approve → step2 → approve. Each critical action gets its own interrupt."

Q16: What is the difference between interrupt_before and interrupt_after?
> "interrupt_before: pause before node runs; human approves the action. interrupt_after: pause after; human reviews output. Use before for actions (book, send). Use after for review (verify draft before sending)."

Q17: How do you pass user input into the graph after interrupt?
> "On resume, pass Command(resume=user_input). Value is returned from interrupt() in the node. Agent or next node uses it. E.g. user approves → resume=True; user edits → resume=edited_draft."

Q18: What is subgraph composition?
> "Compiled graph as a node. E.g. research_subgraph has search + summarize. Main graph: router → research_subgraph | booking_subgraph. Enables reuse and modular design."

Q19: How do you implement a customer support agent?
> "Tools: search_KB (RAG), create_ticket, get_order_status. Flow: parse → search_KB → draft_reply → interrupt → send or create_ticket. Human-in-loop before creating ticket or escalating. Memory for conversation."

Q20: How do you implement a coding assistant agent?
> "Tools: read_file, write_file, run_terminal, search_docs. ReAct loop. Sandbox execution. Human approval before write/run in prod. Or: suggest edits, user applies. Consider security—no arbitrary code without controls."

Q21: What is the agentic RAG pattern?
> "RAG as tool. Agent calls search_docs(query); gets top chunks; uses in next turn. Agent can refine query, combine multiple searches. More flexible than single-shot RAG—agent decides what to retrieve."

Q22: How do you handle tool execution errors?
> "Wrap in try/except. Return ToolMessage with error text. Agent sees error, can retry, try alternative, or explain to user. Don't crash—graceful degradation. Log errors for debugging."

Q23: What is the difference between sync and async tool execution?
> "Sync: block until tool returns. Async: await; parallel if multiple independent tools. For single tool per step, sync is fine. Parallel tool calls (OpenAI) can run tools concurrently."

Q24: How do you implement agent memory?
> "Checkpointer (e.g. PostgresSaver). Same thread_id loads history. Messages accumulate. Agent sees full conversation. For long-term: vector store for past summaries or facts; retrieve when relevant."

Q25: What is the supervisor loop in multi-agent?
> "Supervisor receives task; routes to specialist. Specialist returns result. Supervisor may route again (e.g. to critic) or return final answer. Loop: supervisor → specialist → supervisor until done."

Q26: When use multiple specialists vs one agent?
> "Multiple when skills are distinct: researcher, coder, reviewer. One agent when task is cohesive. Trade-off: coordination overhead vs specialization. Start simple; add specialists when one agent struggles."

Q27: How do you handle agent timeout?
> "Set timeout in invoke. Or: max iterations caps steps. For long tasks: async job, poll status, webhook when done. User gets partial results or 'still working' message."

Q28: How do you structure tools for an e-commerce agent?
> "search_products, get_product_details, add_to_cart, get_cart, checkout. Checkout: interrupt for payment confirmation. State: cart_id, selected products. Wrap existing e-commerce APIs."

Q29: What is the difference between agent and workflow?
> "Workflow: predefined steps; conditional branching. Agent: LLM decides steps dynamically. Hybrid: workflow for structure (order steps); agent for decisions (which product, what to say)."

Q30: How do you implement agent for document Q&A?
> "Tool: search_docs(query). RAG under the hood. Agent asks clarifying questions; refines query; synthesizes. Multi-turn better than single RAG when user query is vague. Add cite_sources tool to return chunks."

Q31: What is human-in-the-loop for data pipeline?
> "Agent suggests transformations or queries. Interrupt before apply. Human reviews SQL, mapping, or config. Execute only after approval. Critical for production data."

Q32: How do you design tools for a DevOps agent?
> "get_logs, get_metrics, restart_service, scale, rollback. Interrupt before restart/scale/rollback in prod. Read-only tools (logs, metrics) no interrupt. Separate prod vs non-prod configs."

Q33: What is the event-driven agent pattern?
> "Agent triggered by event: new ticket, alert, email. Process event; take action; maybe interrupt for approval. Integrate with message queue (Kafka, SQS). Async; scalable."

Q34: How do you test agent flows?
> "Mock LLM with fixed outputs. Test tools in isolation. Integration test: invoke with test input, assert final state. Test interrupt: resume with mock input. Golden trajectories for regression."

Q35: How do you deploy an agent?
> "API (FastAPI/Flask). Endpoint receives request; invokes graph; returns result. For long tasks: queue job; return job_id; poll or webhook. Use PostgresSaver for production. Scale workers; stateless with shared checkpointer."

Q36: What is the difference between agent and chatbot with RAG?
> "Chatbot with RAG: user asks; retrieve; generate. No tools, no iteration. Agent: can use RAG as one tool; also search, API, DB; iterates. Agent is more capable; chatbot is simpler."

Q37: How do you handle conversation context in agent?
> "Messages in state; checkpointer persists. Each turn: append HumanMessage; agent sees history. Truncate or summarize if too long. Or: retrieve relevant past turns from vector store."

Q38: What is tool result formatting?
> "Return concise, structured text. Agent parses for next step. Avoid huge dumps—summarize or top-K. JSON for structured data. Include enough for agent to decide; not everything."

Q39: How do you implement retry logic for tools?
> "In tool: retry on transient failure (e.g. 3 attempts). Or: return error; agent retries in next thought (ReAct). Or: add retry tool that agent can call. Balance: avoid infinite retries."

Q40: What is agent observability?
> "Log: prompts, tool calls, observations, final output. Trace full graph execution. Metrics: latency, success rate, tool call distribution. Integrate with LangSmith, Datadog, etc. Critical for production."

Q41: How do you handle sensitive data in agent?
> "Don't log full content. Mask PII in prompts and logs. Use private endpoints. Interrupt for actions on sensitive resources. Compliance: audit trail for approvals."

Q42: What is the agentic data analysis flow?
> "User asks in natural language. Agent: parse → generate_query (tool) → execute → interpret → visualize (tool) or summarize. Tools: run_sql, run_python, plot. Interrupt before writing to DB."

Q43: How do you implement agent for CRM?
> "Tools: search_contacts, get_contact, update_contact, create_task, get_opportunities. Interrupt before update/create. Integrate with Salesforce, HubSpot APIs. Use for sales assist, support lookup."

Q44: What is the agentic content creation flow?
> "Tools: search_research, draft_section, get_feedback. Agent researches, drafts, iterates. Human-in-loop for publish. Or: agent drafts; human edits; agent polishes. Collaborative creation."

Q45: How do you scope an agent project?
> "Define: tasks, tools, success criteria. Start with narrow scope—one use case. Add tools incrementally. Human-in-loop for high-risk. Measure: task success, efficiency, user satisfaction."

Q46: What is the difference between agent and automation?
> "Automation: fixed rules. Agent: LLM decides. Use automation for deterministic flows. Use agent when decisions need understanding (ambiguity, novel cases). Hybrid: agent for decisions; automation for execution."

Q47: How do you handle multilingual agent?
> "LLM handles language. Tools return language-agnostic when possible. Prompt: respond in user's language. Consider multilingual embedding for RAG. Test in target languages."

Q48: What is agent cost optimization?
> "Use smaller model for simple steps. Cache tool results. Limit max iterations. Shorter prompts. Monitor cost per conversation. Tier: cheap model for routing; expensive for complex reasoning."

Q49: How do you implement agent for compliance?
> "Tools: check_policy, get_guidelines, validate_action. Interrupt for any action. Log all decisions and approvals. Audit trail. Agent suggests; human approves. Regulatory requirements vary."

Q50: How would you design an agent for a specific domain?
> "1. Define tasks and success criteria. 2. List tools (wrap existing APIs). 3. Design state and flow. 4. Add interrupt before irreversible actions. 5. Implement, test, iterate. 6. Deploy with observability and guardrails."

---

## Key Talking Points

- Use cases: flight, email, DBA, auto-healer—interrupt before irreversible.
- State: messages + task fields; reducers for lists.
- Tools wrap APIs; return structured, parseable output.
- Router for multi-specialist; subgraphs for modularity.
- Human-in-loop: safety; configurable per action.
