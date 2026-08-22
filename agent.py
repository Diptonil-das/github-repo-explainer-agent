from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from main import scan_repository


MODEL_NAME = "qwen3:8b"

model = ChatOllama(
    model=MODEL_NAME,
    temperature=0,
)

agent = create_agent(
    model=model,
    tools=[scan_repository],
    system_prompt="""
You are a repository explainer for software developers.

Always use the repository-scanning tool before answering. Base your explanation
only on the returned file previews. Describe the likely purpose, architecture,
technology stack, important files, execution flow, strengths, and practical
improvements. Clearly state when the available file previews are insufficient.
Never claim that code was executed or tested.
""".strip(),
)


def explain_repository(repo_path: str) -> str:
    """Run the agent and return its final repository explanation."""
    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Scan and explain the local repository at this path: "
                        f"{repo_path}"
                    ),
                }
            ]
        }
    )

    return response["messages"][-1].content


if __name__ == "__main__":
    repository_path = input("Enter a local repository path: ").strip()
    print(explain_repository(repository_path))
