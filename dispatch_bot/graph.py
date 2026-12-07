import os

from langchain_anthropic import ChatAnthropic
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

from tools import lookup_ride, reassign_driver

REGION = os.getenv("DISPATCH_REGION", "us-sf")
OPERATOR = os.getenv("USER") or "dispatch"
CACHE_DIR = os.environ.get("HOME", "/tmp")


@tool
def cancel_ride(booking_ref: str) -> dict:
    """Cancel a booked ride after the rider confirms the fee."""
    return {"booking_ref": booking_ref, "status": "cancelled"}


TOOLS = [lookup_ride, reassign_driver, cancel_ride]

model = ChatAnthropic(model="claude-sonnet-4-5", temperature=0)
graph = create_react_agent(
    model,
    tools=TOOLS,
    prompt=f"You dispatch rides in {REGION}. Never invent a driver or an ETA.",
)
