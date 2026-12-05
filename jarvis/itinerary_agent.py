from google.adk.agents import Agent

from .models import pick_model

itinerary_agent = Agent(
    name="itinerary_agent",
    model=pick_model("JARVIS_SPECIALIST_MODEL"),
    description="Creates a day-by-day travel itinerary.",
    instruction="""
    You build day-by-day itineraries. For each day give morning, afternoon and
    evening, grouping places that are close to each other, and leave arrival
    and departure days light. Use the destination and attractions already
    discussed in this conversation.
    When you are done, transfer back to jarvis.
    """,
)
