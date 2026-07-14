import requests
import gradio as gr

API_URL = "http://127.0.0.1:8000/chat"


def chat(message: str, history):
    response = requests.post(
        API_URL,
        json={"query": message},
        timeout=120,
    )

    response.raise_for_status()

    return response.json()["response"]


demo = gr.ChatInterface(
    fn=chat,
    type="messages",
    title="🛍️ AI Shopping Assistant",
    description="Search and compare fashion products using natural language.",
    examples=[
        "I want a pink crop top in UK 16 under £30.",
        "Show me black oversized hoodies in XL.",
        "Find slim-fit jeans under £40.",
        "Compare Adidas Samba and Nike Air Force 1.",
    ],
    theme="soft",
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
    )
