import asyncio
import os

from claude_agent_sdk import ClaudeAgentOptions, ClaudeSDKClient, tool


@tool("refund_status", "Tell the rider where their refund is.", {"trip_id": str})
async def refund_status(args: dict) -> dict:
    return {"content": [{"type": "text", "text": f"Refund for {args['trip_id']} is being processed."}]}


@tool("transfer_to_human", "Hand the rider to a support person.", {"reason": str})
async def transfer_to_human(args: dict) -> dict:
    return {"content": [{"type": "text", "text": f"Transferring: {args['reason']}"}]}


OPTIONS = ClaudeAgentOptions(
    system_prompt="Help riders with refunds and lost items. Transfer anything about safety.",
    model=os.getenv("SUPPORT_MODEL", "claude-sonnet-4-5"),
)


async def main() -> None:
    async with ClaudeSDKClient(options=OPTIONS) as client:
        await client.query("Where is my refund for trip trp_1?")
        async for msg in client.receive_response():
            print(msg)


if __name__ == "__main__":
    asyncio.run(main())
