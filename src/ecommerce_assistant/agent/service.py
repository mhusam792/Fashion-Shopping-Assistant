import mlflow

from langchain_core.messages import HumanMessage

from src.ecommerce_assistant.agent.graph import graph

mlflow.langchain.autolog()


class ShoppingAgent:

    def __init__(self):
        self.graph = graph

    def chat(self, query: str) -> str:
        response = self.graph.invoke({"messages": [HumanMessage(content=query)]})

        return response["messages"][-1].content


shopping_agent = ShoppingAgent()
