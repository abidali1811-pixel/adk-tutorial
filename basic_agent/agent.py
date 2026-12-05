import os

from google.adk.agents.llm_agent import Agent

# This is the file `adk create basic_agent` writes. The only change: adk create
# writes model='gemini-3.5-flash'; here the model comes from DEMO_MODEL in .env
# so you can switch models in one place if one is busy during class.
root_agent = Agent(
    model=os.getenv("DEMO_MODEL", "gemini-3.5-flash"),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
