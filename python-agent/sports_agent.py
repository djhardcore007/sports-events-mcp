import asyncio
import os
import logging

from dotenv import load_dotenv
from mcp_agent.core.fastagent import FastAgent


# Create the application
fast = FastAgent("BALDONTLIE MCP Agent")


@fast.agent(
    name="sports_assistant",
    instruction=(
        "You are a sports assistant that uses the BALLDONTLIE MCP server "
        "to fetch live and historical sports data (NBA, NFL, MLB, EPL, NHL, "
        "WNBA, NCAAF, NCAAB). When appropriate, call MCP tools to answer "
        "questions with up-to-date stats, standings, games, and player info."
    ),
    # This name must match the MCP server name in fastagent.config.yaml
    servers=["balldontlie"],
)
async def main() -> None:
    """
    Simple interactive session with the sports_assistant agent.

    Run with: uv run sports_agent.py --model=<model-name>

    Example model: o3-mini.low, haiku, sonnet, etc., depending on your setup.
    """
    # Ensure BALLDONTLIE_API_KEY is available
    load_dotenv()
    api_key = os.getenv("BALLDONTLIE_API_KEY")
    logging.debug(f"Using BALLDONTLIE_API_KEY: {api_key}")
    if not api_key:
        raise RuntimeError(
            "BALLDONTLIE_API_KEY is not set. "
            "Set it in your environment or a .env file in this directory."
        )

    async with fast.run() as agent:
        # Start an interactive chat with the sports_assistant agent
        # You can type questions like:
        #  - Get the current NBA standings
        #  - Show me LeBron James' season stats
        #  - What are today's NFL games?
        await agent.interactive()


if __name__ == "__main__":
    asyncio.run(main())