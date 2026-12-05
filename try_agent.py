"""Send one message to any agent in this folder from the terminal, no browser.

    uv run python try_agent.py multi_tool_agent "What is the time in India?"

The same thing `adk run` / `adk web` do for you, written out: load .env,
import the agent, start a session, run one turn and print every event so you
can see the tool calls.
"""

import asyncio
import importlib
import sys
from pathlib import Path

from dotenv import load_dotenv

HERE = Path(__file__).resolve().parent
load_dotenv(HERE / ".env")
sys.path.insert(0, str(HERE))

from google.adk.runners import InMemoryRunner  # noqa: E402
from google.genai import types  # noqa: E402


async def main(agent_dir: str, text: str) -> None:
    agent = importlib.import_module(f"{agent_dir}.agent").root_agent
    runner = InMemoryRunner(agent=agent, app_name=agent_dir)
    session = await runner.session_service.create_session(app_name=agent_dir, user_id="student")
    message = types.Content(role="user", parts=[types.Part(text=text)])
    print(f"you > {text}")
    async for event in runner.run_async(user_id="student", session_id=session.id, new_message=message):
        for call in event.get_function_calls():
            print(f"  [{event.author}] calls {call.name}({dict(call.args or {})})")
        for resp in event.get_function_responses():
            print(f"  [{event.author}] {resp.name} returned {resp.response}")
        if event.is_final_response() and event.content and event.content.parts:
            answer = "".join(p.text or "" for p in event.content.parts)
            print(f"{event.author} > {answer}")
    await runner.close()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    asyncio.run(main(sys.argv[1], " ".join(sys.argv[2:])))
