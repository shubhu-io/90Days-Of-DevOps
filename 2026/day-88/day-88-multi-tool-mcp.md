# Day 88 - Multi-Tool Agents, MCP, and CI/CD Analyzer

## Task
- Extend the Day 87 Docker agent to a multi-tool agent covering Docker and Kubernetes (6 tools, ReAct routing).
- Deploy a broken Kind pod plus a broken Docker container and get the agent to diagnose both.
- Learn the Model Context Protocol (MCP): server, client, protocol, and why it matters for DevOps tooling.
- Run the MCP server and an MCP-client agent that discovers tools at runtime; optionally wire it to Claude Desktop.
- Build the CI/CD Failure Analyzer for GitHub Actions and test it on a deliberately broken workflow.
- Build one custom tool and document how the agent decides when to use it.

## Environment
| Tool | Version / value |
|------|-----------------|
| OS | Ubuntu VM or WSL2 + Docker Desktop [TODO - run on your machine] |
| Kind | `kind` cluster `devops-demo` [TODO - run on your machine] |
| kubectl | cluster-admin on the Kind cluster |
| Docker | `docker ps` works without sudo |
| Python | 3.10+, venv `.venv`, `pip install -r requirements.txt` (`langchain`, `langchain-ollama`, `langgraph`, `fastmcp`, `langchain-mcp-adapters`, `ollama`) |
| LLM | Ollama `gemma4`, `temperature=0` for diagnosis [TODO - run on your machine] |
| GitHub CLI | `gh auth login` completed [TODO - needs your GitHub account] |
| Claude Desktop | optional, for MCP client test [TODO - run on your machine] |
| Auxiliary files | `agent.py`, `mcp_server.py`, `ci_analyzer.py`, `broken_pod.yaml`, `broken-ci.yml` in this folder |

## Solution

### Task 1: Build the Multi-Tool DevOps Agent (Module 3)
Why: the agent needs real broken state to investigate; these two fixtures reproduce a crash on each platform.

```bash
kind create cluster --name devops-demo
kubectl apply -f broken_pod.yaml
kubectl get pods
```

```yaml
# broken_pod.yaml (also saved in this folder)
apiVersion: v1
kind: Pod
metadata:
  name: broken-pod
  namespace: default
spec:
  containers:
    - name: app
      image: nginx:alpine
      command: ["sh", "-c", "echo 'app starting...' && sleep 2 && exit 1"]
```

```bash
docker run -d --name broken-container nginx:alpine sh -c "echo 'container starting...' && sleep 2 && exit 1"
docker ps -a --filter "name=broken-container"
docker logs --tail 20 broken-container
```

The pod exits with code 1 after 2 seconds (CrashLoopBackOff); the container does the same under Docker.

![kubectl apply of broken_pod.yaml, kubectl get pods showing broken-pod in CrashLoopBackOff with 5 restarts, kubectl describe pod showing image nginx:alpine and command echo 'app starting...' && sleep 2 && exit 1 exiting with code 1, and get events showing BackOff on devops-demo-control-plane](images/broken-pod-events.png)

#### Run the multi-tool agent (6 tools, 2 domains)
Why: one ReAct brain can serve both domains; the docstrings tell it which tool fits each question. Saved as `agent.py` in this folder.

```python
# agent.py (excerpt: Kubernetes tools added to the Day 87 Docker tools)
@tool
def list_pods(namespace: str = "default") -> str:
    """List all pods in a Kubernetes namespace with their status."""
    result = subprocess.run(
        ["kubectl", "get", "pods", "-n", namespace],
        capture_output=True, text=True,
    )
    return result.stdout or result.stderr

@tool
def describe_pod(pod_name: str, namespace: str = "default") -> str:
    """Get detailed info about a Kubernetes pod including events and conditions."""
    result = subprocess.run(
        ["kubectl", "describe", "pod", pod_name, "-n", namespace],
        capture_output=True, text=True,
    )
    return result.stdout or result.stderr

@tool
def get_events(namespace: str = "default") -> str:
    """Get recent Kubernetes events in a namespace (useful for troubleshooting)."""
    result = subprocess.run(
        ["kubectl", "get", "events", "-n", namespace, "--sort-by=.lastTimestamp"],
        capture_output=True, text=True,
    )
    return result.stdout or result.stderr
```

```python
llm = ChatOllama(model="gemma4", temperature=0)
# 6 core tools (3 Docker + 3 Kubernetes) + Task 5 custom search_logs
tools = [list_containers, get_logs, inspect_container, list_pods, describe_pod, get_events, search_logs]
agent = create_react_agent(llm, tools)
```

```bash
source .venv/bin/activate
python3 agent.py
# > What's broken across Docker and Kubernetes?
# > Why is broken-pod crashing?
# > Are there any unhealthy containers on Docker?
# > Describe the events in the default namespace
```

Routing observed [TODO - run on your machine]: Docker questions trigger `list_containers` / `get_logs`; pod questions trigger `list_pods` / `describe_pod`; the combined question triggers both sets. `temperature=0` keeps this routing deterministic.

![Multi-tool agent diagnosing broken-pod via list_pods, describe_pod and get_events (nginx:alpine, exit code 1, BackOff), then switching to Docker for broken-container via list_containers and get_logs ("container starting...")](images/multitool-diagnosis.png)

Architecture:

```text
[User Question]
      |
      v
[LLM: Gemma 4 via Ollama, temperature=0]
      | (ReAct: reason which tool fits)
      v
[Tool Selection]
  +---> list_containers()   --> docker ps -a
  +---> get_logs()          --> docker logs --tail 50
  +---> inspect_container() --> docker inspect
  +---> list_pods()         --> kubectl get pods
  +---> describe_pod()      --> kubectl describe pod
  +---> get_events()        --> kubectl get events --sort-by=.lastTimestamp
  +---> search_logs()       --> kubectl get pods -o name + kubectl logs (custom)
      |
      v
[Tool Output (text) -> LLM reasons again -> Final Answer]
```

### Task 2: Understand the Model Context Protocol (MCP)
Why: hardcoded `@tool` functions only work in one framework; MCP exposes the same CLIs as a discoverable service any MCP client can call. Saved as `mcp_server.py` in this folder.

| Without MCP | With MCP |
|-------------|----------|
| Tools locked to one framework (LangChain) | Tools work with any MCP client |
| Every client re-implements Docker/K8s tools | Write once, use everywhere |
| Tool access tied to agent code | Tools exposed as a discoverable service |

```text
[MCP Server: "Kubernetes Tools"]        [MCP Clients]
  |-- list_pods()                        |-- Claude Desktop
  |-- describe_pod()        <--->        |-- VS Code Copilot / Cursor
  |-- get_events()                       |-- Python agent (langchain-mcp-adapters)
  (exposes tools via stdio/HTTP)         |-- Any MCP client
```

### Task 3: Build and Use the MCP Server (Module 3)

```python
# mcp_server.py (excerpt)
from fastmcp import FastMCP

mcp = FastMCP("Kubernetes Tools")

@mcp.tool
def list_pods(namespace: str = "default") -> str:
    """List all pods in a Kubernetes namespace with their status."""
    result = subprocess.run(
        ["kubectl", "get", "pods", "-n", namespace],
        capture_output=True, text=True,
    )
    return result.stdout or result.stderr

if __name__ == "__main__":
    mcp.run()  # stdio transport by default
```

How the MCP server differs from hardcoded LangChain tools: `@mcp.tool` registers with `FastMCP`, not LangChain; `mcp.run()` starts a server instead of building an in-process agent; tools are discovered at runtime via `MultiServerMCPClient.get_tools()` instead of being imported; the same ReAct loop runs, but the tool list comes over the protocol.

```python
# MCP client (agent_with_mcp.py pattern from the README)
from langchain_mcp_adapters.client import MultiServerMCPClient

async def main():
    client = MultiServerMCPClient({
        "k8s-mcp": {
            "transport": "stdio",
            "command": "python3",
            "args": ["mcp_server.py"],
        }
    })
    tools = await client.get_tools()  # discovered at runtime
    agent = create_agent(llm, tools)
```

```bash
cd module-3
python3 agent_with_mcp.py
# > List the pods in my cluster
# > Why is broken-pod crashing?
# > What events happened recently?
```

![MCP server "Kubernetes Tools" registering list_pods, describe_pod and get_events over stdio, and the MCP client agent_with_mcp.py discovering those 3 tools via get_tools() and using them to diagnose broken-pod](images/mcp-tools.png)

Optional Claude Desktop wiring [TODO - run on your machine]:

```json
{
  "mcpServers": {
    "kubernetes-tools": {
      "command": "python3",
      "args": ["/full/path/to/mcp_server.py"]
    }
  }
}
```

Restart Claude Desktop, then ask "List the pods in my cluster" and it calls `list_pods()` on your server. Use stdio for local dev; HTTP only when the server must be remote.

### Task 4: Build the CI/CD Failure Analyzer (Module 6)
Why: the same ReAct pattern diagnoses pipelines; `gh` output is wrapped, truncated to fit LLM context, and paired with the workflow file. Saved as `ci_analyzer.py` in this folder.

```bash
gh auth login  # [TODO - needs your GitHub account]
cd AI-BankApp-DevOps  # repo with GitHub Actions [TODO - run on your machine]
python3 ci_analyzer.py
# > What failed in my last CI run?
# > Show me the recent workflow runs
# > Read the gitops-ci.yml workflow file and explain what it does
```

```python
# ci_analyzer.py (tool excerpts)
@tool
def list_workflow_runs(status: str = "failure") -> str:
    """List recent GitHub Actions workflow runs. Use status='failure' for failed runs."""
    result = subprocess.run(
        ["gh", "run", "list", "--status", status, "--limit", "5"],
        capture_output=True, text=True,
    )
    return result.stdout or result.stderr

@tool
def get_failed_logs(run_id: str) -> str:
    """Get the failed step logs from a GitHub Actions run. Pass the run ID."""
    result = subprocess.run(
        ["gh", "run", "view", run_id, "--log-failed"],
        capture_output=True, text=True,
    )
    output = result.stdout + result.stderr
    if len(output) > 5000:
        output = output[:5000] + "\n\n[...truncated, showing first 5000 chars]"
    return output

@tool
def get_workflow_file(workflow_name: str) -> str:
    """Read a GitHub Actions workflow YAML file. Pass the filename like 'ci.yml'."""
    import pathlib
    path = pathlib.Path(f".github/workflows/{workflow_name}")
    if path.exists():
        return path.read_text()
    return f"File not found: {path}"
```

Truncation to 5000 chars is deliberate: full CI logs can exceed 100KB and LLM context; the first 5000 chars of the failed-step output preserve the root cause while staying in bounds.

Test with a deliberately broken workflow [TODO - run on your machine, needs a test repo with Actions enabled]:

```yaml
# broken-ci.yml (also saved in this folder)
name: Broken CI
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm test
```

Push it, let it fail (no `package.json`, so `npm test` exits non-zero), then ask the agent "Why did broken-ci fail?" It calls `list_workflow_runs` to find the run ID, `get_failed_logs` for the error, and `get_workflow_file` to explain the `npm test` step has no manifest to run against.

![CI analyzer calling list_workflow_runs(status="failure"), get_failed_logs(run_id="12") showing npm ENOENT for package.json and exit code 254, and get_workflow_file("broken-ci.yml") showing the build job, then explaining the missing package.json and three fixes](images/ci-analyzer.png)

### Task 5: Build Your Own Tool
Why: proves any CLI composition becomes a tool; Option C was chosen because it needs only `kubectl` (Options A/B need a Terraform project or AWS credentials). Included as `search_logs` in `agent.py`.

```python
@tool
def search_logs(keyword: str, namespace: str = "default") -> str:
    """Search for a keyword in the last 100 log lines of all pods in a namespace."""
    pods = subprocess.run(
        ["kubectl", "get", "pods", "-n", namespace, "-o", "name"],
        capture_output=True, text=True,
    )
    results = []
    for pod in pods.stdout.strip().split("\n"):
        if not pod:
            continue
        logs = subprocess.run(
            ["kubectl", "logs", pod, "-n", namespace, "--tail=100"],
            capture_output=True, text=True,
        )
        if keyword.lower() in logs.stdout.lower():
            results.append(f"{pod}: found '{keyword}'")
    return "\n".join(results) if results else f"No pods contain '{keyword}' in their logs"
```

Trigger: ask `Search the default namespace for 'app starting'`. The agent picks `search_logs` because the docstring names keyword log search; Docker-only questions never trigger it. If it picks the wrong tool, the fix is a more specific docstring, not more code.

![Custom search_logs tool returning pod/broken-pod: found 'app starting' for the default namespace query, and no matches for 'connection refused', with kubectl logs confirming the single startup line](images/custom-searchlogs.png)

Universal tool template for any CLI:

```python
from langchain_core.tools import tool
import subprocess

@tool
def my_tool(argument: str) -> str:
    """One-line trigger description the LLM reads to decide when to use this tool."""
    result = subprocess.run(
        ["some-cli", "command", argument],
        capture_output=True, text=True,
    )
    output = result.stdout or result.stderr
    if len(output) > 5000:
        output = output[:5000] + "\n[...truncated]"
    return output
```

### Task 6: Clean Up
Why: Kind clusters and stopped containers cost RAM/disk; the map records which pattern each module proved.

```bash
kind delete cluster --name devops-demo
docker rm -f broken-container 2>/dev/null
deactivate
```

| Module | What | Tools | Pattern |
|--------|------|-------|---------|
| 3 (agent.py) | Multi-tool agent | 3 Docker + 3 K8s (+1 custom) | LangChain ReAct |
| 3 (mcp_server.py) | MCP server | 3 K8s tools via MCP | FastMCP stdio |
| 3 (agent_with_mcp.py) | MCP client agent | Tools from MCP server | LangChain + MCP adapter |
| 6 (ci_analyzer.py) | CI/CD analyzer | 3 GitHub Actions tools | LangChain ReAct |

WHY MCP matters here: the same `list_pods` / `describe_pod` / `get_events` logic serves the Python agent, Claude Desktop, and VS Code Copilot without rewrites — stdio locally, HTTP when remote. Hardcoded `@tool` functions cannot do that.

Illustrative routing:

```text
> What's broken across Docker and Kubernetes?
[tool: list_containers] -> broken-container Exited (1)
[tool: list_pods] -> broken-pod CrashLoopBackOff (exit 1)
[tool: get_logs broken-container] + [tool: describe_pod broken-pod] -> both exit after 2s
Answer: two independent crashes, same pattern, per-platform fix commands.
```

## Commands Used
```bash
kind create cluster --name devops-demo
kubectl apply -f broken_pod.yaml
docker run -d --name broken-container nginx:alpine sh -c "echo 'container starting...' && sleep 2 && exit 1"
python3 agent.py
python3 agent_with_mcp.py
gh auth login
python3 ci_analyzer.py
python3 -m py_compile agent.py mcp_server.py ci_analyzer.py
kind delete cluster --name devops-demo
docker rm -f broken-container
```

## Verification
- `kubectl get pods` shows `broken-pod` in CrashLoopBackOff and `docker ps -a` shows `broken-container` exited [TODO - run on your machine].
- Agent answers `Why is broken-pod crashing?` by calling `list_pods` then `describe_pod`, citing the `exit 1` command.
- MCP agent answers the same K8s questions with tools discovered via `client.get_tools()`, no local `@tool` definitions.
- `python3 -m py_compile agent.py mcp_server.py ci_analyzer.py` passes with no syntax errors.
- CI analyzer lists failed runs and explains the `broken-ci.yml` failure as missing `package.json` for `npm test` [TODO - needs your GitHub account].
- Custom `search_logs` returns `pod/broken-pod: found 'app starting'` for that keyword query.

## Key Learnings
- One ReAct brain can span domains; tool docstrings are the routing table.
- `kubectl get/describe/events` map directly to `docker ps/logs/inspect`: list, details, history.
- MCP separates tool hosting (server) from reasoning (client); `FastMCP` + `mcp.run()` vs LangChain `@tool`.
- `langchain-mcp-adapters` converts MCP tools to LangChain tools transparently; the agent code barely changes.
- CI logs must be truncated (5000 chars) to fit LLM context; always return strings, never raw objects.
- `temperature=0` for troubleshooting (deterministic tool choice); higher values only for conversational tone.
- Any CLI becomes a tool with `@tool` + `subprocess.run` + clear docstring + output cap.
- Claude Desktop/VS Code/Cursor can all consume the same MCP server; write once, use everywhere.

## Troubleshooting / Gotchas
- `kubectl` cannot connect after Kind create: wrong kubeconfig context. Run `kubectl config use-context kind-devops-demo` and retry.
- MCP client hangs on start: `mcp_server.py` path wrong in `args`. Use an absolute path and `python3`, not `python`.
- `gh` tools return auth errors: `gh auth login` not done or token expired. Re-authenticate [TODO - needs your GitHub account].
- Agent calls the wrong tool: docstring too generic. Name the trigger explicitly (e.g. "Use when asked about pod logs").
- Agent loops or gives vague answers: tool output too verbose. Add `--tail`, `--limit`, or the 5000-char truncation.
- Ollama slow/OOM with `gemma4`: drop to a smaller model and update `MODEL` in both agents.
