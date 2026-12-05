# adk-tutorial: the demo folder for "Production AI Agents with Google ADK"

Every subfolder is one ADK agent, laid out exactly as `adk create` makes them
(`__init__.py` + `agent.py`). Run `uv run adk web` from this folder and all five
appear in the agent picker. Tested on 28 Nov 2026 with uv 0.12, google-adk
2.15.1 and Python 3.12.

| Folder | What it shows | Teaching point |
|---|---|---|
| `basic_agent/` | The agent `adk create` generates | `name`, `model`, `description`, `instruction` |
| `multi_tool_agent/` | Two Python functions as tools (ADK's official quickstart, more cities) | The model chooses the tool and its arguments; your code runs it |
| `litellm_agent/` | A model reached through LiteLLM | `LiteLlm(model="provider/model")` for OpenAI, Claude, Ollama, ... |
| `mcp_agent/` | Tools from two MCP servers: one we wrote, one official (filesystem) | `McpToolset`, `tool_filter`, anyone can write an MCP server |
| `jarvis/` | Root agent delegating to three specialist sub-agents | `sub_agents`, `description`-driven delegation, mixing models |
| `notebook/ADK_Session_Companion.ipynb` | All of the above in one notebook (Colab-ready) | For learners without a working local setup; shows the Runner behind `adk web` |

## Setup (once)

### 1. Install uv

uv installs Python packages much faster than pip, and it downloads Python 3.12
for you, so you don't need to install Python first.

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac or Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then **close and reopen the terminal** (if you use VS Code's terminal, quit and
reopen VS Code) and check that `uv --version` prints a version.

Script blocked, for example on a company laptop? Any of these installs the same
uv: `winget install --id=astral-sh.uv -e` (Windows), `brew install uv` (Mac),
or `pip install uv` (any machine that already has Python).

### 2. Install this folder

Put the folder somewhere with a short path, such as `C:\adk-tutorial` or
`Documents\adk-tutorial` (see the last row of "If something fails").

```powershell
cd adk-tutorial
uv venv --python 3.12               # makes .venv with Python 3.12 (downloads Python if needed)
uv pip install -r requirements.txt  # installs ADK and the rest, much faster than pip
copy .env.example .env              # Mac/Linux: cp .env.example .env
```

Open `.env` and paste your key from https://aistudio.google.com/apikey into
`GOOGLE_API_KEY` and `GEMINI_API_KEY`.

`uv venv` ends with "Activate with: ...". Skip that: put `uv run` in front of
every command instead (`uv run adk web`), and it uses this folder's `.venv`
for you. `requirements.txt` lists what the folder needs, with ADK pinned to the
version tested here (2.15.1). The install takes about a minute the first
time and a few seconds after that. Do it before class, so nothing downloads
during the session.

The MCP filesystem server needs Node.js (`npx`). Without it, `mcp_agent` still
runs with the server in `travel_mcp_server.py`.

### Seen pip commands somewhere? Put uv in front

The post-read, the recording and most tutorials use pip. The same commands work
with `uv` in front, only faster:

| You see | Type |
|---|---|
| `python -m venv .venv`, then activate | `uv venv --python 3.12`, then `uv run` in front of commands |
| `pip install google-adk` (or `pip3`) | `uv pip install google-adk` |
| `pip install litellm` | `uv pip install "litellm>=1.84,<1.106.3"`: the range ADK supports (a bare install pulls a newer one) |
| `pip install -r requirements.txt` | `uv pip install -r requirements.txt` |
| `python agent.py`, `adk web` | `uv run python agent.py`, `uv run adk web` |

The same two install commands set up any other folder: old code from the
post-read, or a project of your own. With no `requirements.txt`, copy this
folder's one next to your code first.

## Run

```powershell
uv run adk web --port 8000                  # browser UI at http://127.0.0.1:8000, pick an agent top-left
uv run adk web --port 8000 --reload_agents  # also picks up edits to agent.py without a restart
uv run adk run multi_tool_agent             # chat in the terminal instead
uv run adk create my_agent                  # add your own agent next to the five
uv run python try_agent.py jarvis "Plan 4 days in Bali in January for two, mid budget"
```

Stop the server with Ctrl+C.

## Prompts that show each idea

| Agent | Try |
|---|---|
| basic_agent | `What is the capital of India?` then `What is the weather in Delhi right now?` (no tool: it has to admit it cannot know) |
| multi_tool_agent | `What is the time in India?`, `Weather in Bengaluru and the time in London?`, `Weather in Paris?` (tool returns an error) |
| litellm_agent | `Which model are you?` |
| mcp_agent | `Convert 50000 INR to IDR`, `What should I pack for 5 days somewhere tropical?`, `What time is my flight? Check my trip files.` |
| jarvis | `Plan a 4-day trip to Bali in January for two people, mid budget` |

In `adk web`, open the Events tab to see each tool call, its arguments and the
result, and the graph of which agent handled the turn.

## If something fails

| You see | Meaning | Fix |
|---|---|---|
| `'uv' is not recognized` / `command not found: uv` | The terminal was opened before uv was installed | Close and reopen the terminal; in VS Code, quit and reopen VS Code |
| `'adk' is not recognized` | `adk` was typed without `uv run` | `uv run adk web --port 8000` |
| `adk web` or `adk create` seems stuck | It is waiting for your answer to "Enable telemetry? [Y/n]" (asked once) | Type `n` and press Enter |
| `503 UNAVAILABLE ... high demand` | Google's capacity for that model is busy right now | Set `DEMO_MODEL=gemini-3.5-flash-lite` in `.env` (on new projects `gemini-2.5-flash` is closed: "no longer available to new users") |
| `429 RESOURCE_EXHAUSTED` | You hit the free tier's per-minute or per-day request limit | Wait a minute, use a lighter model, or enable billing on the key's project |
| `ValueError: No API key was provided` | `.env` not found or key name wrong | The name must be `GOOGLE_API_KEY`; `.env` must be in this folder or the agent folder |
| LiteLLM `UnicodeDecodeError` on Windows | Windows default encoding | `$env:PYTHONUTF8 = "1"`, then run the command again |
| LiteLLM `FileNotFoundError` naming `...\litellm_core_utils\tokenizers\...` (Windows) | The folder's path is too long: LiteLLM saves a file inside `.venv`, and Windows refuses paths over 260 characters | Move the folder somewhere short (`C:\adk-tutorial`), delete its `.venv` folder, then run the two install commands again |
| `uv run adk` still not found right after installing | Another environment (conda, or a venv) was active, so `uv pip` installed into that one | `conda deactivate` (or `deactivate`), then run the two install commands again in this folder |
| `A directory already exists at: .venv` | `uv venv` ran a second time, for example after the pre-work | Nothing is wrong: go on with `uv pip install -r requirements.txt` |

`.env`, `.venv/` and `.adk/` (local session storage, `session.db`) are
git-ignored. Never commit `.env`.
