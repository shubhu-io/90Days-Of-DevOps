"""Docker Troubleshooter Agent (Module 2, extended with Task 6 tools).

ReAct agent over local Ollama (gemma4) with Docker CLI tools:
- list_containers / get_logs / inspect_container (base)
- list_images / restart_container (Task 6 extensions)
"""

import subprocess

from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent

MODEL = "gemma4"


def _run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout or result.stderr


@tool
def list_containers() -> str:
    """List all Docker containers (running and stopped)."""
    return _run(["docker", "ps", "-a"])


@tool
def get_logs(container_name: str) -> str:
    """Get the last 50 lines of logs from a Docker container."""
    return _run(["docker", "logs", "--tail", "50", container_name])


@tool
def inspect_container(container_name: str) -> str:
    """Get detailed info about a Docker container (state, config, network)."""
    return _run(["docker", "inspect", container_name])


@tool
def list_images() -> str:
    """List all Docker images on this machine with their sizes."""
    return _run(["docker", "images"])


@tool
def restart_container(container_name: str) -> str:
    """Restart a Docker container."""
    return _run(["docker", "restart", container_name])


def main() -> None:
    llm = ChatOllama(model=MODEL, temperature=0)
    tools = [
        list_containers,
        get_logs,
        inspect_container,
        list_images,
        restart_container,
    ]
    agent = create_react_agent(llm, tools)
    print("Docker troubleshooter ready. Ask e.g. 'Why is broken-app crashing?'")
    print("Type 'exit' to quit.")
    for line in iter(input, None):
        question = line.strip() if isinstance(line, str) else ""
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        result = agent.invoke({"messages": [("user", question)]})
        print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
