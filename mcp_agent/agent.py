"""MCP agent: tools that live in a separate MCP server, connected with McpToolset.

Setup: MCP support is an optional extra in ADK 2.x (plain google-adk does not
include it). It is already in this folder's requirements.txt; in your own project:
uv pip install "google-adk[mcp]".

Two servers are connected:
1. travel_mcp_server.py, our own server in this folder (always on).
2. The official filesystem MCP server, started with npx, limited to the
   trip_files folder. Only added when Node.js/npx is installed.

ADK connects, asks each server for its tool list (list_tools), and hands those
tools to the model like any other tool. `adk web` starts and stops the server
processes for you.
"""

import os
import shutil
import sys
from pathlib import Path

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters

HERE = Path(__file__).resolve().parent

tools = [
    McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command=sys.executable,  # same Python (and venv) as adk
                args=[str(HERE / "travel_mcp_server.py")],
            ),
            timeout=30,
        ),
    )
]

if shutil.which("npx"):
    tools.append(
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=["-y", "@modelcontextprotocol/server-filesystem", str(HERE / "trip_files")],
                ),
                timeout=60,  # the first run downloads the package
            ),
            # Expose only what the agent needs (ADK docs: always filter MCP tools).
            tool_filter=["list_directory", "read_text_file", "read_file"],
        )
    )

# Provider/model names such as openai/gpt-4o are routed through LiteLLM.
MODEL = os.getenv("MCP_AGENT_MODEL") or os.getenv("DEMO_MODEL", "gemini-3.5-flash")

root_agent = Agent(
    name="mcp_travel_agent",
    model=LiteLlm(model=MODEL) if "/" in MODEL else MODEL,
    description="Travel helper whose tools come from MCP servers.",
    instruction=(
        "You help with trip preparation. Use convert_currency for money questions "
        "and packing_list for what to pack. If file tools are available, the trip "
        "documents are in the allowed folder: list it, then read the file you need. "
        "Say that currency rates are demo rates."
    ),
    tools=tools,
)
