import os

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

MODEL = os.getenv("MY_AGENT_MODEL", "gemini-3.5-flash")

root_agent = Agent(
    model=LiteLlm(model=MODEL) if "/" in MODEL else MODEL,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
