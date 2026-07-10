from langchain_core.messages import SystemMessage
from langchain_ollama import ChatOllama

from src.ecommerce_assistant.agent.prompts import SYSTEM_PROMPT
from src.ecommerce_assistant.agent.state import AgentState
from src.ecommerce_assistant.tools.eccommerce_tools import (
    compare_products,
    get_product_details,
    search_products,
)

TOOLS = [
    search_products,
    get_product_details,
    compare_products,
]

MODELS = ["phi4-mini:latest", "qwen3:1.7b", "llama3.1:8b", "qwen3:8b"]
MODEL = MODELS[-1]
llm = ChatOllama(
    model=MODEL,
    temperature=0,
).bind_tools(TOOLS)


def chatbot(state: AgentState) -> dict:
    """
    Process the conversation and determine the next action.

    The chatbot receives the conversation history, prepends the
    system prompt, invokes the language model with tool-calling
    capabilities, and returns the generated AI message.

    Args:
        state: Current graph state containing the conversation history.

    Returns:
        dict: Updated state containing the assistant response.
    """

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state.messages,
    ]

    response = llm.invoke(messages)

    return {"messages": [response]}
