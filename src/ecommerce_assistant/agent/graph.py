from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from src.ecommerce_assistant.agent.nodes import chatbot
from src.ecommerce_assistant.agent.state import AgentState
from src.ecommerce_assistant.tools.eccommerce_tools import (
    compare_products,
    get_product_details,
    search_products,
)

tools = [
    search_products,
    get_product_details,
    compare_products,
]

builder = StateGraph(AgentState)

# Nodes
builder.add_node("chatbot", chatbot)
builder.add_node("tools", ToolNode(tools))

# Edges
builder.add_edge(START, "chatbot")

builder.add_conditional_edges(
    "chatbot",
    tools_condition,
    {
        "tools": "tools",
        END: END,
    },
)

builder.add_edge("tools", "chatbot")

graph = builder.compile()
