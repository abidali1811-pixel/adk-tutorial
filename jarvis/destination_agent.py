from google.adk.agents import Agent

from .models import pick_model

destination_agent = Agent(
    name="destination_agent",
    model=pick_model("JARVIS_SPECIALIST_MODEL"),
    # The root agent reads this description to decide when to hand work here.
    description="Recommends travel destinations, areas to stay and top attractions.",
    instruction="""
    You recommend destinations. Given the traveller's wishes (place or region,
    dates or season, interests, group), suggest where to go and why: the best
    areas to stay, five to eight attractions, and what the weather is usually
    like in that season. If the user already chose a place, focus on areas and
    attractions inside it. Keep it short and practical.
    When you are done, transfer back to jarvis.
    """,
)
