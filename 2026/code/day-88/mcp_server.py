"""Kubernetes MCP server (Module 3).

Exposes Kubernetes tools via the Model Context Protocol (FastMCP).
Any MCP-compatible client (Claude Desktop, VS Code Copilot, Cursor,
or a LangChain agent via langchain-mcp-adapters) can discover and call them.
"""

import subprocess

from fastmcp import FastMCP

mcp = FastMCP("Kubernetes Tools")


def _run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout or result.stderr


@mcp.tool
def list_pods(namespace: str = "default") -> str:
    """List all pods in a Kubernetes namespace with their status."""
    return _run(["kubectl", "get", "pods", "-n", namespace])


@mcp.tool
def describe_pod(pod_name: str, namespace: str = "default") -> str:
    """Get detailed info about a Kubernetes pod including events and conditions."""
    return _run(["kubectl", "describe", "pod", pod_name, "-n", namespace])


@mcp.tool
def get_events(namespace: str = "default") -> str:
    """Get recent Kubernetes events in a namespace."""
    return _run(
        ["kubectl", "get", "events", "-n", namespace, "--sort-by=.lastTimestamp"]
    )


if __name__ == "__main__":
    mcp.run()
