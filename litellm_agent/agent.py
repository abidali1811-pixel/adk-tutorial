"""LiteLLM agent: the same kind of agent, on a model ADK does not serve itself.

ADK talks to Gemini directly. For any other provider (OpenAI, Anthropic,
Ollama, Mistral, ...) wrap the model name in LiteLlm. LiteLLM translates ADK's
request into that provider's API.

Setup: this folder's requirements.txt installs LiteLLM in the range ADK
2.15.1 supports (litellm>=1.84,<1.106.3). A bare `pip install litellm` pulls a
newer version than ADK supports. Then put the provider's key in .env, e.g. OPENAI_API_KEY=..., and set
    LITELLM_MODEL=openai/gpt-4o

Model strings are "provider/model". Without an OpenAI key this demo routes
Gemini THROUGH LiteLLM (gemini/gemini-3.5-flash-lite, key in GEMINI_API_KEY), so
you can still show the wrapper working in class.

Windows: if LiteLLM raises UnicodeDecodeError, set PYTHONUTF8=1 (ADK docs).
"""

import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm  # note: lite_llm / LiteLlm

MODEL = os.getenv("LITELLM_MODEL", "gemini/gemini-3.5-flash-lite")

root_agent = Agent(
    name="litellm_agent",
    model=LiteLlm(model=MODEL),
    description="A general assistant running on a model reached through LiteLLM.",
    instruction=(
        "You are a concise assistant. When asked which model you are, say you "
        f"are running through LiteLLM on '{MODEL}'."
    ),
)
