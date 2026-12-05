from google.adk.agents import Agent

from .models import pick_model


def estimate_trip_cost(nights: int, travellers: int, hotel_per_night_inr: int,
                       food_per_person_per_day_inr: int, flights_per_person_inr: int) -> dict:
    """Adds up a trip budget in Indian rupees.

    Args:
        nights: Number of hotel nights.
        travellers: Number of people travelling.
        hotel_per_night_inr: Hotel cost per night for the whole group, in INR.
        food_per_person_per_day_inr: Food and local transport per person per day, in INR.
        flights_per_person_inr: Return flight cost per person, in INR.

    Returns:
        dict: the line items and the total.
    """
    hotel = nights * hotel_per_night_inr
    food = (nights + 1) * travellers * food_per_person_per_day_inr
    flights = travellers * flights_per_person_inr
    return {"status": "success", "hotel_inr": hotel, "food_and_local_inr": food,
            "flights_inr": flights, "total_inr": hotel + food + flights}


budget_agent = Agent(
    name="budget_agent",
    model=pick_model("JARVIS_SPECIALIST_MODEL"),
    description="Estimates the trip budget: flights, hotels, food and local travel, in INR.",
    instruction="""
    You estimate trip budgets. Pick typical price levels for the destination
    and the budget the user asked for (budget / mid / luxury), then call
    estimate_trip_cost to add them up; do not do the arithmetic yourself.
    Present the line items and the total, and say clearly that these are
    estimates, not live prices or bookings.
    When you are done, transfer back to jarvis.
    """,
    tools=[estimate_trip_cost],
)
