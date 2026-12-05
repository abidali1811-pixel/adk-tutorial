"""Pick a model by name from .env.

A plain name ("gemini-3.5-flash") goes to Gemini directly. A "provider/model"
name ("openai/gpt-4o", "anthropic/claude-...") goes through LiteLLM, which
needs that provider's key in .env (OPENAI_API_KEY, ANTHROPIC_API_KEY, ...).
This is how one team can run an expensive model for the root agent and cheap
ones for the specialists.
"""

import os

from google.adk.models.lite_llm import LiteLlm


def pick_model(env_var: str):
    name = os.getenv(env_var) or os.getenv("DEMO_MODEL", "gemini-3.5-flash")
    return LiteLlm(model=name) if "/" in name else name
