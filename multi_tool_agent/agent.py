"""Multi-tool agent: two plain Python functions given to the model as tools.

Based on ADK's official quickstart (https://adk.dev/tutorials/multi-tool-agent/).
The official version only knows New York; this one knows a few more cities.

What to point out in class:
- A tool is an ordinary Python function. ADK reads its name, type hints and
  docstring and sends them to the model as the tool's description.
- The model decides WHETHER to call a tool and with WHAT arguments. Your code
  runs the function and the result goes back to the model.
- Return a dict with a status, so the model can tell success from failure.
"""

import datetime
import os
from zoneinfo import ZoneInfo  # on Windows this needs `tzdata` (in requirements.txt)

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# Demo data. In a real agent this would call a weather API.
WEATHER = {
    "new york": "sunny, 25 °C (77 °F)",
    "bengaluru": "light rain, 22 °C",
    "mumbai": "humid and cloudy, 31 °C",
    "london": "overcast, 14 °C",
}

TIMEZONES = {
    "new york": "America/New_York",
    "india": "Asia/Kolkata",
    "bengaluru": "Asia/Kolkata",
    "mumbai": "Asia/Kolkata",
    "delhi": "Asia/Kolkata",
    "london": "Europe/London",
    "tokyo": "Asia/Tokyo",
}


def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    report = WEATHER.get(city.strip().lower())
    if report:
        return {"status": "success", "report": f"The weather in {city} is {report}."}
    return {
        "status": "error",
        "error_message": f"Weather information for '{city}' is not available.",
    }


def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city or country.

    Args:
        city (str): The name of the city (or country) for which to retrieve the current time.

    Returns:
        dict: status and result or error msg.
    """
    tz_identifier = TIMEZONES.get(city.strip().lower())
    if not tz_identifier:
        return {
            "status": "error",
            "error_message": f"Sorry, I don't have timezone information for {city}.",
        }
    now = datetime.datetime.now(ZoneInfo(tz_identifier))
    return {
        "status": "success",
        "report": f"The current time in {city} is {now.strftime('%Y-%m-%d %H:%M:%S %Z%z')}",
    }


# A provider/model name (for example, openai/gpt-4o) must go through LiteLLM.
MODEL = os.getenv("MULTI_TOOL_MODEL") or os.getenv("DEMO_MODEL", "gemini-3.5-flash")

root_agent = Agent(
    name="weather_time_agent",
    model=LiteLlm(model=MODEL) if "/" in MODEL else MODEL,
    description="Agent to answer questions about the time and weather in a city.",
    instruction=(
        "You are a helpful agent who can answer user questions about the time "
        "and weather in a city. Use the tools; if a tool returns an error, "
        "say so plainly instead of guessing."
    ),
    tools=[get_weather, get_current_time],
)
