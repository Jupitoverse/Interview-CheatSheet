# LangGraph – Interview Guide (45+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| StateGraph | State + nodes + edges; cycles, conditionals |
| add_messages | Reducer that appends messages |
| tools_condition | Routes to tools if tool_calls, else END |
| interrupt_before | Pause for human approval; resume |

---

## Top 50 Interview Q&A – LangGraph

Q1: What is LangGraph and how is it different from LangChain?
> "LangGraph extends LangChain with graph-based workflows. It adds StateGraph—nodes, edges, and state that flows through the graph. Key difference: cycles (agent loops), conditional routing, and explicit state. LangChain chains are mostly linear. LangGraph is for multi-step flows with branching and loops."

Q2: When would you choose LangGraph over a simple chain?
> "When I need conditional routing (by intent or tool result), loops (agent calling tools until done), human-in-the-loop (pause for approval), or persistent state across steps. Simple chains are for linear prompt → LLM → parse. Graphs handle complexity."

Q3: What is a StateGraph?
> "A graph where nodes are functions and edges define transitions. State is a TypedDict that flows through. Each node takes state, returns updates. Edges can be fixed (add_edge) or conditional (add_conditional_edges). Supports cycles for agent loops."

Q4: What does a node function return?
> "A dict of state updates. You only return fields you change. The runtime merges with existing state. For lists (e.g. messages), use a reducer like add_messages so updates append instead of replace."

Q5: What is add_messages and why use it?
> "A reducer for the messages field. When multiple nodes add messages (agent, tools), add_messages appends to the list instead of overwriting. Without it, the last node would replace all messages. Essential for conversation state."

Q6: How do you define state?
> "TypedDict with optional Annotated for reducers: class State(TypedDict): messages: Annotated[list, add_messages]; extra: str. Each key can have a reducer or default (replace). State flows through every node."

Q7: What is add_edge vs add_conditional_edges?
> "add_edge(A, B): always go from A to B. add_conditional_edges(A, condition_fn, path_map): condition_fn receives state, returns a key; path_map maps that key to the next node. Use for routing by intent, tool result, or done."

Q8: What is tools_condition?
> "A function that checks the last message. If it has tool_calls, return 'tools'; else return '__end__'. Used in add_conditional_edges after the agent node. Routes to ToolNode when the model wants to call tools, else ends."

Q9: How does the agent–tool loop work?
> "START → agent → tools_condition. If tool_calls: → ToolNode (executes tools, returns ToolMessages) → agent (loop). If no tool_calls: → END. Agent decides; ToolNode executes; state gets updated; agent sees tool results and continues or finishes."

Q10: What is ToolNode?
> "A node that executes tool calls from the last AIMessage. You pass the list of tools. It finds tool_calls in the message, runs each, returns ToolMessages. Add it as a node and route to it when tools_condition says 'tools'."

Q11: What is a checkpointer and why use it?
> "Persists graph state. Enables memory (conversation history), human-in-the-loop (pause and resume), and time travel. InMemorySaver for dev; PostgresSaver for production. Required for interrupt and for multi-turn memory."

Q12: What is thread_id?
> "Identifies a conversation or session. Pass in config: config={'configurable': {'thread_id': 'user_123'}}. Same thread_id loads same history from checkpointer. Use per user or per chat session."

Q13: How do you implement human-in-the-loop?
> "Use interrupt_before or interrupt_after on a node. When the graph hits that node, it pauses, persists state, returns to caller. Caller shows user (e.g. approval form), gets input, resumes with graph.invoke(Command(resume=user_input), config)."

Q14: What is interrupt() inside a node?
> "interrupt(prompt) pauses and waits for user input. When resumed, the value passed to Command(resume=...) is returned from interrupt(). Use for inline human input: feedback = interrupt('Please approve:')."

Q15: What is Command(resume=...)?
> "When resuming after an interrupt, you pass Command(resume=value). The value is injected where interrupt() was called. Enables human-in-the-loop: graph pauses, you collect input, resume with that input."

Q16: Why is checkpointer required for interrupt?
> "Interrupt persists state so the graph can resume later. Without checkpointer, state is lost when the graph returns. Checkpointer stores the state; on resume, it loads and continues from the interrupt point."

Q17: What stream modes are available?
> "updates: only what changed per node. values: full state after each node. messages: LLM tokens as generated (for chat UI). debug: checkpoints, tasks. Choose by use case—updates for UI deltas, messages for token streaming."

Q18: When use stream vs invoke?
> "invoke: blocking, returns final state. stream: yields chunks as the graph runs. Use stream for real-time UI updates, progress, or token-by-token chat. invoke when you need the full result and don't care about intermediate state."

Q19: What is a subgraph?
> "A compiled graph used as a node in another graph. Enables modular design: e.g. a 'research' subgraph that does search + summarize. Add as node: builder.add_node('research', research_graph)."

Q20: How do you implement a supervisor pattern?
> "One node (supervisor) receives the task, decides which specialist agent handles it, and routes accordingly. Use add_conditional_edges from supervisor; condition returns agent name. Each specialist is a node or subgraph."

Q21: How do you handle errors in a LangGraph?
> "Wrap tool execution in try/except; return ToolMessage with error text. Agent can see the error and retry or explain. For node failures, catch and return error state or route to fallback node. Don't let unhandled exceptions crash the graph."

Q22: What is the difference between interrupt_before and interrupt_after?
> "interrupt_before: pause before the node runs; human can approve that it will run. interrupt_after: pause after; human can review output before continuing. Use before for pre-approval (e.g. send email); after for review."

Q23: How do you pass config to the graph?
> "graph.invoke(input, config={'configurable': {'thread_id': 'x'}}). config flows to all nodes. Use for thread_id, user_id, or custom params. Nodes can read via config."

Q24: What is RunnableConfig?
> "Config passed through the graph. Contains configurable (thread_id, etc.), callbacks, tags. Passed to invoke/stream. Nodes receive it if they need it."

Q25: How do you add a system message to state?
> "Include SystemMessage in the initial messages or in a node. messages: [SystemMessage(content='You are...'), HumanMessage(content=user_input)]. add_messages will append. Agent sees it in context."

Q26: What message types does LangGraph use?
> "HumanMessage, AIMessage, SystemMessage (from LangChain). ToolMessage for tool results. AIMessage can have tool_calls when the model wants to call tools. All go in the messages list."

Q27: How do you implement streaming tokens in chat?
> "Use stream_mode='messages'. Stream from the graph; filter for AIMessage chunks. Each chunk has content delta. Or stream the underlying LLM directly if you only need tokens from one node."

Q28: What is the START and END node?
> "START: entry point; graph begins here. END: terminal; graph stops. add_edge(START, 'first_node'). Conditional edges can map to END when done. END is a sentinel, not a function."

Q29: Can you have multiple conditional edges from one node?
> "Yes. add_conditional_edges(node, condition_fn, path_map). condition_fn returns a key; path_map maps keys to next nodes. One node can route to many. Or use multiple add_conditional_edges for different routing logic (order may matter)."

Q30: How do you implement branching by user intent?
> "Add a 'router' node that classifies intent (e.g. with LLM or classifier). add_conditional_edges('router', lambda s: get_intent(s), {'book': 'book_node', 'search': 'search_node'}). Route to different subgraphs by intent."

Q31: What is a reducer and when do you need a custom one?
> "Reducer merges updates into state. add_messages is built-in. Custom: def merge_dict(left, right): return {**left, **right}. Use when default replace doesn't work—e.g. merging dicts or appending to lists."

Q32: How do you implement memory across turns?
> "Use a checkpointer and same thread_id. Messages accumulate in state. On each invoke, pass new HumanMessage; state includes previous messages. The graph loads state from checkpointer, so agent sees full history."

Q33: What is PostgresSaver?
> "Checkpointer that stores state in Postgres. For production—persists across restarts. Configure with connection string. Use instead of InMemorySaver for multi-instance or durable memory."

Q34: How do you add a node?
> "builder.add_node('name', node_function). node_function is sync or async, takes state, returns dict. Can be a compiled graph (subgraph)."

Q35: How do you set the entry point?
> "add_edge(START, 'first_node'). Or add_conditional_edges(START, ...) if entry depends on input."

Q36: What happens if a conditional edge returns a missing key?
> "path_map must include the key. If condition returns a key not in path_map, it's an error. Use a default in path_map: {'yes': 'a', 'no': 'b', '__default__': 'fallback'} if supported."

Q37: How do you debug a LangGraph?
> "Use stream_mode='debug' for full checkpoint info. Add logging in nodes. Use LangSmith for tracing. Inspect state between nodes. Print or log state in condition functions."

Q38: Can nodes be async?
> "Yes. async def node(state): await something(). LangGraph runs async nodes in the event loop. Mix sync and async; graph handles it."

Q39: How do you implement a plan-and-execute pattern?
> "Plan node: break task into steps. Execute node: run one step (maybe with tools). Conditional: more steps? → execute : END. State holds plan and current step. Loop until plan done."

Q40: What is the difference between LangGraph and a state machine?
> "LangGraph is a state machine with LLM nodes and flexible state. State flows through; nodes can be probabilistic (LLM). Conditional edges for routing. More general than a classic FSM—state can be complex (messages, etc.)."

Q41: How do you implement a multi-agent system?
> "Multiple agent nodes; supervisor routes to them. Or linear pipeline: agent1 → agent2 → agent3. Or network with multiple entry points. Use subgraphs for each agent's logic."

Q42: How do you limit the number of tool calls?
> "tools_condition can count tool_calls in state; if over limit, return '__end__' instead of 'tools'. Or add a node that checks and routes to END. AgentExecutor in LangChain has max_iterations; in LangGraph you implement the cap."

Q43: What is interrupt_after used for?
> "Pause after a node so the user can review output before continuing. E.g. after 'draft_reply': show draft, user edits, resume with edited content. Ensures human sees and approves before next step."

Q44: How do you pass data from one node to another?
> "Via state. Node returns dict; merged into state. Next node receives full state. Use consistent keys. Reducers control how updates merge."

Q45: How do you implement retries for a node?
> "Wrap node logic in retry loop. Or add a 'retry' path in conditional edges—on failure, route back to same node with retry count. Or use LangChain's retry for LLM calls inside the node."

Q46: What is the state schema used for?
> "TypedDict defines structure. LangGraph uses it to validate and merge. Good for type hints and documentation. Optional but recommended."

Q47: How do you run a LangGraph in production?
> "Compile with PostgresSaver checkpointer. Run behind FastAPI/Flask. Use same thread_id per conversation. Handle interrupt by storing pending state, showing UI, resuming on user action. Monitor and log."

Q48: How do you test a LangGraph?
> "Unit test nodes with mock state. Integration test: invoke with test input, assert final state. Mock LLM and tools. Use InMemorySaver for tests. Test interrupt by resuming with mock input."

Q49: What is the difference between stream updates and values?
> "updates: only the delta each node produced. values: full state after each node. updates is smaller; values is complete. Use updates for UI that applies deltas; values when you need full state per step."

Q50: How would you design a flight booking agent in LangGraph?
> "Nodes: intent, search_flights, book_flight, confirm. State: messages, origin, dest, date, search_results, selected_id. Conditional: intent → search or end; after search → select; interrupt_before book_flight for approval. Tools: search_flights, book_flight. Checkpointer for multi-turn."

---

## Key Talking Points

- LangGraph: stateful graphs, cycles, conditional routing.
- State: TypedDict; add_messages for conversation.
- tools_condition: route to tools or END.
- Checkpointer: memory, interrupt. PostgresSaver for prod.
- interrupt_before: human approval before critical action.
