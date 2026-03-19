# LangGraph – Interview-Ready Code Snippets

from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import ToolNode, tools_condition

# --- State ---
from typing import Annotated
from langgraph.graph.message import add_messages
class State(TypedDict):
    messages: Annotated[list, add_messages]

# --- Build graph ---
builder = StateGraph(State)
builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition, ["tools", "__end__"])
builder.add_edge("tools", "agent")

# --- Compile with memory + interrupt ---
checkpointer = MemorySaver()
graph = builder.compile(checkpointer=checkpointer, interrupt_before=["send_email"])
config = {"configurable": {"thread_id": "1"}}
r = graph.invoke({"messages": [HumanMessage("Hi")]}, config)

# --- Stream ---
for chunk in graph.stream({"messages": [...]}, config, stream_mode="updates"):
    print(chunk)

# --- Resume after interrupt ---
from langgraph.types import Command
r = graph.invoke(Command(resume="approved"), config)
