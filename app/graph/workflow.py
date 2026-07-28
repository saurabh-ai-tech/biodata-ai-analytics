from langgraph.graph import StateGraph, START, END

from app.graph.state import GraphState
from app.memory.memory_manager import memory

from app.graph.nodes import (
    intent_node,
    schema_node,
    context_node,
    query_generation_node,
    query_validation_node,
    query_executor_node,
    kpi_node,
    statistics_node,
    insight_node,
    visualization_node,
    response_node,
)

builder = StateGraph(GraphState)

builder.add_node("intent", intent_node)
builder.add_node("schema", schema_node)
builder.add_node("context", context_node)
builder.add_node("query_generation", query_generation_node)
builder.add_node("query_validation", query_validation_node)
builder.add_node("query_executor", query_executor_node)
builder.add_node("kpi", kpi_node)
builder.add_node("statistics", statistics_node)
builder.add_node("insight", insight_node)
builder.add_node("visualization", visualization_node)
builder.add_node("response", response_node)

builder.add_edge(START, "intent")
builder.add_edge("intent", "schema")
builder.add_edge("schema", "context")
builder.add_edge("context", "query_generation")
builder.add_edge("query_generation", "query_validation")
builder.add_edge("query_validation", "query_executor")
builder.add_edge("query_executor", "kpi")
builder.add_edge("kpi", "statistics")
builder.add_edge("statistics", "insight")
builder.add_edge("insight", "visualization")
builder.add_edge("visualization", "response")
builder.add_edge("response", END)

# Compile graph with memory checkpointer enabled for conversation history/persistence
graph = builder.compile(
    checkpointer=memory
)