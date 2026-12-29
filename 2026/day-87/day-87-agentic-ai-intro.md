# Day 87 - Introduction to Agentic AI for DevOps

## Task
- Define AI agents vs chatbots and why CLI-heavy DevOps work fits agents.
- Explain the ReAct (Reason + Act + Observe) loop with the `broken-app` example.
- Set up Ollama + Gemma 4 and the Python (LangChain/LangGraph) environment; run the pre-flight check.
- Build and run the Docker Error Explainer (single LLM call, no tools).
- Build and run the Docker Troubleshooter Agent (three Docker tools, autonomous diagnosis).
- Extend the agent with a new tool and note system-prompt/temperature effects and safety guardrails.

## Environment
| Tool | Version / value |
|------|-----------------|
| OS | Ubuntu VM or WSL2 + Docker Desktop |
| Ollama | local runtime, model `gemma4` (~5GB RAM) [TODO - run on your machine] |
| Python | 3.10+, venv `.venv`, `pip install -r requirements.txt` |
| Packages | `ollama`, `langchain`, `langchain-ollama`, `langgraph`, `fastmcp`, `langchain-mcp-adapters` |
| Docker | `docker ps` works without sudo |
| kubectl / kind | installed (checked by `verify_setup.py`, used Days 88-89) |
| Auxiliary files | `explainer.py`, `agent.py` (extended) in this folder |
| Reference repo | `https://github.com/TrainWithShubham/agentic-ai-for-devops` [TODO - run on your machine] |

## Solution

### Task 1: Understand Agentic AI for DevOps
Why: chatbots generate text; agents execute operations. DevOps is already CLI operations, so wrapping CLIs as tools is a direct mapping.

- **Chatbot:** input text -> output text. Cannot run `docker logs` or read cluster state.
- **Agent:** LLM + **tools** (Python functions wrapping CLIs/APIs) + orchestration loop. The LLM decides *which* tool, *with what args*, reads the output, and repeats.
- DevOps example: "Why is my pod crashing?" -> agent calls `kubectl get pods`, sees `CrashLoopBackOff`, calls `kubectl describe pod`, reads events, states root cause. No hard-coded runbook branch for that path.
- Components: **LLM** (brain: Gemma 4 locally, Claude/GPT in production), **tools** (hands: `subprocess.run` wrappers), **framework** (`create_react_agent` runs the loop), **MCP** (Day 88 standard for exposing tools to any client).

#### The ReAct pattern
Why: ReAct is the loop every later agent reuses; understanding Think/Act/Observe makes agent logs readable.

```text
User: "Why is broken-app crashing?"

Agent THINKS: I should check which containers are running
Agent ACTS:   calls list_containers()
Agent OBSERVES: broken-app is in "Restarting" state

Agent THINKS: I should check the logs
Agent ACTS:   calls get_logs("broken-app")
Agent OBSERVES: "app starting..." then exit

Agent THINKS: The container exits immediately after starting
Agent ANSWERS: "The container crashes because the entrypoint
                command exits with code 1 after 2 seconds..."
```

No step told it to check logs; the log-check decision came from the `Restarting` observation plus the tool docstrings.

### Task 2: Set Up the Environment
Why: local LLM removes API keys/cost; the venv pins agent dependencies; the check fails fast before confusing agent errors.

```bash
git clone https://github.com/TrainWithShubham/agentic-ai-for-devops.git
cd agentic-ai-for-devops
```

```bash
# Linux
curl -fsSL https://ollama.com/install.sh | sh
# macOS
brew install ollama
```

```bash
ollama serve &
ollama pull gemma4
ollama list
# Should show gemma4 in the list [TODO - run on your machine]
```

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

```bash
python3 module-0/verify_setup.py
```

```text
  [PASS] Python 3.10+
  [PASS] Docker
  [PASS] kubectl
  [PASS] Kind
  [PASS] Ollama + gemma4

  5/5 -- you're ready for Day 1!
```

![verify_setup.py reporting 5/5 PASS (Python 3.10+, Docker, kubectl, Kind, Ollama + gemma4), ollama list showing gemma4:latest, and LangChain/LangGraph versions imported from the venv](images/verify-setup.png)

If `gemma4` is too slow, substitute a smaller model (`ollama pull gemma3:4b`) and change `model="gemma3:4b"` in both scripts.

### Task 3: Build the Docker Error Explainer (Module 1)
Why: proves the system-prompt + temperature basics before adding the complexity of tools and loops. Saved as `explainer.py` in this folder.

```python
response = ollama.chat(
    model="gemma4",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": error},
    ],
    options={"temperature": 0.3},
)
```

```bash
source .venv/bin/activate
python3 explainer.py
# paste one of:
# docker: Error response from daemon: Conflict. The container name "/myapp" is already in use.
# Error response from daemon: ... Bind for 0.0.0.0:8080 failed: port is already allocated.
# Error response from daemon: pull access denied for mycompany/private-app, repository does not exist or may require 'docker login'.
```

System prompt sets persona + output contract (cause + fix + commands); `temperature: 0.3` keeps answers deterministic for technical use. Removing the system prompt yields rambling generic answers; raising temperature adds creativity at the cost of repeatability.

![Docker Error Explainer turning a "Bind for 0.0.0.0:8080 failed: port is already allocated" error into cause, fix, and docker commands via gemma4 at temperature 0.3](images/explainer-output.png)

### Task 4: Build the Docker Troubleshooter Agent (Module 2)
Why: this is the first autonomous loop: the LLM picks tools and order by itself. Saved as `agent.py` in this folder (extended version; base had the first three tools).

```python
@tool
def list_containers() -> str:
    """List all Docker containers (running and stopped)."""
    result = subprocess.run(["docker", "ps", "-a"], capture_output=True, text=True)
    return result.stdout or result.stderr

@tool
def get_logs(container_name: str) -> str:
    """Get the last 50 lines of logs from a Docker container."""
    result = subprocess.run(
        ["docker", "logs", "--tail", "50", container_name],
        capture_output=True, text=True,
    )
    return result.stdout + result.stderr

@tool
def inspect_container(container_name: str) -> str:
    """Get detailed info about a Docker container (state, config, network)."""
    result = subprocess.run(
        ["docker", "inspect", container_name],
        capture_output=True, text=True,
    )
    return result.stdout or result.stderr
```

```python
llm = ChatOllama(model="gemma4", temperature=0)
tools = [list_containers, get_logs, inspect_container]
agent = create_react_agent(llm, tools)
```

Each tool follows the same contract: `@tool` registers it, the **docstring** is what the LLM reads to choose it, `subprocess.run` executes the CLI, and the return is always a **string** the LLM can read. `temperature=0` makes tool selection deterministic.

```bash
docker run -d --name broken-app nginx:alpine sh -c "echo 'app starting...' && sleep 2 && exit 1"
source .venv/bin/activate
python3 agent.py
# > Why is broken-app crashing?
# 1. calls list_containers() -> Restarting
# 2. calls get_logs("broken-app") -> "app starting..." then exit
# 3. calls inspect_container("broken-app") -> exit code 1
# 4. answers with root cause
```

![Docker Troubleshooter Agent diagnosing broken-app: ReAct trace calls list_containers (Restarting), get_logs ("app starting..."), inspect_container (ExitCode 1 with entrypoint exiting after 2s), then explains the root cause and fix](images/agent-diagnosis.png)

```bash
# further probes:
# > List all my running containers
# > What image is broken-app using?
# > Is any container using port 8080?
docker rm -f broken-app
```

### Task 5: Understand the Agent Architecture
Why: the architecture is domain-agnostic; adding a tool proves any CLI becomes automatable the same way.

```text
[User Question]
      |
      v
[LLM: Gemma 4 via Ollama]
      | (ReAct: Reason what tool to use)
      v
[Tool Selection]
      |
      +---> list_containers()   --> docker ps -a
      +---> get_logs()          --> docker logs
      +---> inspect_container() --> docker inspect
      +---> list_images()       --> docker images        (added)
      +---> restart_container() --> docker restart       (added)
      |
      v
[Tool Output (text)]
      |
      v
[LLM reads output, reasons again]
      | (repeat until answer is ready)
      v
[Final Answer to User]
```

### Task 6: Experiment and Extend

```python
@tool
def list_images() -> str:
    """List all Docker images on this machine with their sizes."""
    result = subprocess.run(["docker", "images"], capture_output=True, text=True)
    return result.stdout or result.stderr

@tool
def restart_container(container_name: str) -> str:
    """Restart a Docker container."""
    result = subprocess.run(["docker", "restart", container_name], capture_output=True, text=True)
    return result.stdout or result.stderr
```

```python
tools = [list_containers, get_logs, inspect_container, list_images, restart_container]
```

Ask the extended agent `What images do I have and how much space are they using?` (uses `list_images`) and `broken-app keeps crashing, can you restart it?` (uses `restart_container`). Safety note: `restart_container` is mutating — in production gate it with a confirmation prompt and an allow-list of container names; open-ended restart/delete tools are how agents cause outages (guardrails arrive Day 89).

![Extended Docker Troubleshooter Agent using list_images to list six local images totalling about 1.59 GB, then calling restart_container("broken-app") only after an explicit user request and noting the entrypoint still needs fixing](images/custom-tool.png)

Agent vs workflow — WHY agents fit DevOps:

| Aspect | Fixed workflow/runbook | ReAct agent |
|--------|------------------------|-------------|
| Path | pre-coded branches | LLM picks tools per observation |
| Unknown errors | fails outside script | reasons from tool output |
| Output | exit codes / fixed text | natural-language diagnosis + commands |
| Risk | predictable | needs guardrails for mutating tools |

Illustrative agent trace:

```text
> Why is broken-app crashing?
[tool: list_containers] -> broken-app Restarting (Exited 1, 2s ago)
[tool: get_logs broken-app] -> "app starting..." then exit
[tool: inspect_container broken-app] -> ExitCode 1, OOMKilled false
Answer: entrypoint exits 1 after 2s; fix the command, not Docker.
```

## Commands Used
```bash
git clone https://github.com/TrainWithShubham/agentic-ai-for-devops.git
ollama serve &
ollama pull gemma4
ollama list
python3 -m venv .venv; source .venv/bin/activate; pip install -r requirements.txt
python3 module-0/verify_setup.py
python3 explainer.py
docker run -d --name broken-app nginx:alpine sh -c "echo 'app starting...' && sleep 2 && exit 1"
python3 agent.py
docker rm -f broken-app
python3 -m py_compile explainer.py agent.py
```

## Verification
- `ollama list` shows `gemma4` and `python3 module-0/verify_setup.py` reports 5/5 PASS [TODO - run on your machine].
- `python3 explainer.py` explains all three sample errors with cause + fix commands.
- `broken-app` container reproduces the crash (`docker ps -a` shows Restarting, logs show `app starting...`).
- Agent answers `Why is broken-app crashing?` after calling `list_containers` -> `get_logs` -> `inspect_container` in that order.
- Extended agent answers the image-space question via `list_images` and restarts on request via `restart_container`.
- `python3 -m py_compile explainer.py agent.py` passes with no syntax errors.

## Key Learnings
- An agent is an LLM plus tools plus a reasoning loop; a chatbot is text-in/text-out only.
- ReAct = Reason (which tool?), Act (call it), Observe (read output), repeat until answerable.
- Tool docstrings are the LLM's API docs; vague docstrings cause wrong tool choices.
- Tools must return strings; LLMs cannot consume binary or rich objects directly.
- `temperature=0` for deterministic ops work; low non-zero (0.3) for single-shot explanations.
- System prompts define persona and output shape; small wording changes visibly change answer quality.
- The `@tool` + `subprocess.run` pattern wraps any CLI (`docker`, `kubectl`, `terraform`, `gh`) identically.
- Mutating tools need guardrails (confirmations, allow-lists); read-only tools are safe to expose broadly.

## Troubleshooting / Gotchas
- Ollama slow/OOM: Gemma 4 needs ~5GB free RAM. Drop to `gemma3:4b` and update `model=` in both files.
- `ollama serve` already running: second `serve` fails to bind. Use the existing daemon; just run `ollama pull gemma4`.
- Agent picks the wrong tool: rewrite the docstring to name the exact trigger (e.g. "use when asked about image sizes").
- Agent loops forever: tool output too verbose/confusing. Trim to needed lines (e.g. `--tail 50`, `jq` the inspect JSON).
- `docker: permission denied`: user not in `docker` group. Add with `sudo usermod -aG docker $USER`, then re-login.
- `langgraph` / `langchain-ollama` import errors: venv not activated or `requirements.txt` partially installed. Recreate `.venv` and reinstall.
