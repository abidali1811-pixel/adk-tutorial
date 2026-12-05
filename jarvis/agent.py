"""Jarvis: a root agent that delegates to three specialist sub-agents.

Recreated from the session's final project. The root agent does not plan the
trip itself; it hands each part to the specialist whose `description` fits.
In ADK this hand-off is the model's decision on every turn (ADK adds a
transfer_to_agent tool automatically), so the descriptions are what steer it.

Models: every agent reads its model from .env through pick_model(). Put a
"provider/model" name in JARVIS_ROOT_MODEL (e.g. openai/gpt-4o, needs
OPENAI_API_KEY) to run the root on another provider through LiteLLM, as the
session did, while the specialists stay on a cheaper Gemini model.
"""

from google.adk.agents import Agent

from .budget_agent import budget_agent
from .destination_agent import destination_agent
from .itinerary_agent import itinerary_agent
from .models import pick_model

root_agent = Agent(
    name="jarvis",
    model=pick_model("JARVIS_ROOT_MODEL"),
    description="A multi-agent travel planning assistant.",
    instruction="""
    You are Jarvis, a travel planning assistant.

    Delegate tasks to your specialist agents:
    - destination_agent: recommends destinations, areas and attractions.
    - budget_agent: estimates the trip budget.
    - itinerary_agent: creates the daily itinerary.

    For a full trip request, go to destination_agent first, then
    itinerary_agent, then budget_agent. Ask one short question only if the
    destination or the number of days is missing.

    When the specialists are done, combine their answers into one plan:
    destination and where to stay, day-by-day itinerary, budget, and practical
    tips. Do not invent live prices or bookings.
    """,
    sub_agents=[
        destination_agent,
        budget_agent,
        itinerary_agent,
    ],
)
