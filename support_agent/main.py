import asyncio
import os

from agents import Agent, Runner, function_tool


@function_tool
def refund_status(trip_id: str) -> str:
    """Tell the rider where their refund is."""
    return f"Refund for {trip_id} is being processed."


@function_tool
def transfer_to_human(reason: str) -> str:
    """Hand the rider to a support person."""
    return f"Transferring: {reason}"


support = Agent(
    name="Rider support",
    instructions="Help riders with refunds and lost items. Transfer anything about safety.",
    model=os.getenv("SUPPORT_MODEL", "gpt-4.1-mini"),
    tools=[refund_status, transfer_to_human],
)


async def main() -> None:
    result = await Runner.run(support, "Where is my refund for trip trp_1?")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
