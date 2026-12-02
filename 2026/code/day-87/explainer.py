"""Docker Error Explainer (Module 1).

Reads a Docker error from stdin and asks the local Ollama model (gemma4)
for a short plain-English explanation plus fix commands.
"""

import sys

import ollama

MODEL = "gemma4"

SYSTEM_PROMPT = """You are a Docker expert. When given a Docker error, explain:
1. What went wrong (plain English)
2. Most likely cause
3. How to fix it (with commands)
Keep it short."""


def main() -> None:
    print("Paste a Docker error (empty line to finish):")
    lines = []
    for line in sys.stdin:
        if line.strip() == "" and lines:
            break
        lines.append(line)
    error = "".join(lines).strip()
    if not error:
        print("No input provided.", file=sys.stderr)
        raise SystemExit(1)

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": error},
        ],
        options={"temperature": 0.3},
    )
    print(response["message"]["content"])


if __name__ == "__main__":
    main()
