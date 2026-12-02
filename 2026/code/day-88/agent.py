"""Multi-tool DevOps agent (Module 3).

ReAct agent over local Ollama (gemma4) with 6 tools across 2 domains:
- Docker: list_containers / get_logs / inspect_container
- Kubernetes: list_pods / describe_pod / get_events
- Plus Task 5 custom tool (Option C): search_logs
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
    """List all Docker containers (running and stopped). Use when asked about Docker containers."""
    return _run(["docker", "ps", "-a"])


@tool
def get_logs(container_name: str) -> str:
    """Get the last 50 lines of logs from a Docker container. Pass the container name."""
    return _run(["docker", "logs", "--tail", "50", container_name])


@tool
def inspect_container(container_name: str) -> str:
    """Get detailed info about a Docker container (state, config, network). Pass the container name."""
    return _run(["docker", "inspect", container_name])


@tool
def list_pods(namespace: str = "default") -> str:
    """List all pods in a Kubernetes namespace with their status."""
    return _run(["kubectl", "get", "pods", "-n", namespace])


@tool
def describe_pod(pod_name: str, namespace: str = "default") -> str:
    """Get detailed info about a Kubernetes pod including events and conditions."""
    return _run(["kubectl", "describe", "pod", pod_name, "-n", namespace])


@tool
def get_events(namespace: str = "default") -> str:
    """Get recent Kubernetes events in a namespace (useful for troubleshooting)."""
    return _run(
        ["kubectl", "get", "events", "-n", namespace, "--sort-by=.lastTimestamp"]
    )


@tool
def search_logs(keyword: str, namespace: str = "default") -> str:
    """Search for a keyword in the last 100 log lines of all pods in a namespace."""
    pods = subprocess.run(
        ["kubectl", "get", "pods", "-n", namespace, "-o", "name"],
        capture_output=True,
        text=True,
    )
    results: list[str] = []
    for pod in pods.stdout.strip().split("\n"):
        if not pod:
            continue
        logs = subprocess.run(
            ["kubectl", "logs", pod, "-n", namespace, "--tail=100"],
            capture_output=True,
            text=True,
        )
        if keyword.lower() in logs.stdout.lower():
            results.append(f"{pod}: found '{keyword}'")
    if results:
        return "\n".join(results)
    return f"No pods contain '{keyword}' in their logs"


def main() -> None:
    llm = ChatOllama(model=MODEL, temperature=0)
    tools = [
        list_containers,
        get_logs,
        inspect_container,
        list_pods,
        describe_pod,
        get_events,
        search_logs,
    ]
    agent = create_react_agent(llm, tools)
    print("Multi-tool agent ready. Ask about Docker and Kubernetes.")
    print("Type 'exit' to quit.")
    while True:
        question = input("> ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        result = agent.invoke({"messages": [("user", question)]})
        print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
