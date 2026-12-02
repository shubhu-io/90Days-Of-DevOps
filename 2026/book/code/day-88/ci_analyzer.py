"""CI/CD Failure Analyzer (Module 6).

ReAct agent over local Ollama (gemma4) with GitHub CLI tools:
- list_workflow_runs / get_failed_logs / get_workflow_file
Run inside a repo that has GitHub Actions (e.g. AI-BankApp-DevOps).
Requires `gh auth login` first.
"""

import pathlib
import subprocess

from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent

MODEL = "gemma4"


def _run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout or result.stderr


@tool
def list_workflow_runs(status: str = "failure") -> str:
    """List recent GitHub Actions workflow runs. Use status='failure' for failed runs."""
    return _run(["gh", "run", "list", "--status", status, "--limit", "5"])


@tool
def get_failed_logs(run_id: str) -> str:
    """Get the failed step logs from a GitHub Actions run. Pass the run ID."""
    result = subprocess.run(
        ["gh", "run", "view", run_id, "--log-failed"],
        capture_output=True,
        text=True,
    )
    output = result.stdout + result.stderr
    if len(output) > 5000:
        output = output[:5000] + "\n\n[...truncated, showing first 5000 chars]"
    return output


@tool
def get_workflow_file(workflow_name: str) -> str:
    """Read a GitHub Actions workflow YAML file. Pass the filename like 'ci.yml'."""
    path = pathlib.Path(f".github/workflows/{workflow_name}")
    if path.exists():
        return path.read_text()
    return f"File not found: {path}"


def main() -> None:
    llm = ChatOllama(model=MODEL, temperature=0)
    tools = [list_workflow_runs, get_failed_logs, get_workflow_file]
    agent = create_react_agent(llm, tools)
    print("CI analyzer ready. Ask e.g. 'What failed in my last CI run?'")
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
