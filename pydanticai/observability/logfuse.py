"""
Pydantic AI integration with Langfuse for observability.
This script demonstrates how to instrument a Pydantic AI agent with Langfuse tracing.
"""

import asyncio
from dotenv import load_dotenv
from langfuse import get_client
from pydantic_ai import Agent, RunContext

# Load environment variables
load_dotenv()

# Initialize Langfuse client
langfuse = get_client()

# Verify Langfuse connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")

# Initialize Pydantic AI instrumentation
Agent.instrument_all()

# Create the roulette agent
roulette_agent = Agent(
    'groq:llama-3.3-70b-versatile',
    deps_type=int,
    system_prompt=(
        'Use the `roulette_wheel` function to see if the '
        'customer has won based on the number they provide.'
    ),
    instrument=True
)


@roulette_agent.tool
async def roulette_wheel(ctx: RunContext[int], square: int) -> str:
    """Check if the square is a winner."""
    return 'winner' if square == ctx.deps else 'loser'


async def main():
    """Run the roulette agent with a test input."""
    success_number = 18
    result = await roulette_agent.run(
        'Put my money on square eighteen',
        deps=success_number
    )
    print(result.output)


if __name__ == '__main__':
    asyncio.run(main())