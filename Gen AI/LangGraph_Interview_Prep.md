# Agentic AI & LangGraph Interview Prep

Everything you need to crack agentic AI interviews.

---

## 1. LangGraph Fundamentals

### Q: What is LangGraph?
**A:** LangGraph builds **stateful, multi-step AI agent workflows** using graph-based architectures. Nodes + edges, loops, branching, human-in-the-loop.

### Q: LangGraph vs LangChain?
**A:** LangChain = chains (linear), prompts, tools. LangGraph = graphs (cycles, conditionals, multi-agent).

### Q: StateGraph?
**A:** State + nodes + edges. State flows through; nodes return updates. Supports conditional edges and cycles.

### Q: Reducer (add_messages)?
**A:** How state is merged. `add_messages` appends messages instead of replacing.

---

## 2. Agentic AI

### Q: What is an AI Agent?
**A:** LLM that **plans, acts (tools), observes**, iterates until done.

### Q: ReAct?
**A:** Reason + Act. Think → call tool → observe → repeat.

### Q: Checkpointer?
**A:** Persists state per `thread_id`. Enables memory, time travel, human-in-the-loop.

---

## 3. Streaming

| stream_mode | What it streams |
|-------------|-----------------|
| `"updates"` | Deltas per node (UI updates) |
| `"values"`  | Full state per step (debugging) |
| `"messages"`| LLM tokens (chat UI) |

---

## 4. Human-in-the-Loop

```python
graph = builder.compile(checkpointer=checkpointer, interrupt_before=["send_email"])
# Resume: graph.invoke(Command(resume="approved"), config)
```

---

## 5. Keywords

StateGraph, Node, Edge, tools_condition, ToolNode, Checkpointer, thread_id, ReAct, stream_mode, interrupt_before, MCP.
