from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from main import scan_repository


model = ChatOllama(
    model="qwen3:8b",
    temperature=0
)

agent = create_agent(
    model=model,
    tools=[scan_repository],
    system_prompt="""
    You are a GitHub Repository Explainer Agent.
    Use tools to scan a local repository before explaining it.
    Explain the project structure, likely purpose, tech stack, and improvement suggestions.
    Give beginner-friendly but professional feedback.
    """
)


if __name__ == "__main__":
    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": "Explain this repository: ~/langchain-projects/coding-assistant-agent"
            }
        ]
    })

    print(response["messages"][-1].content)
