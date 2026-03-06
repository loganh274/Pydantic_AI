import asyncio
import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from rich.console import Console
from rich.markdown import Markdown
from rich.rule import Rule

# Load environment variables from .env file
load_dotenv()

console = Console()

agent = Agent(
    'openrouter:stepfun/step-3.5-flash:free',
    system_prompt="You are a helpful assistant that provides information about foods. You can answer questions about different types of foods, their nutritional values, and recipes.",
)

async def main():
    print("Sending prompt to the agent...")

    # Send a prompt to the agent and await the response
    result = await agent.run(
        "What are your top 3 favorite gluten-free foods?"
    )

    console.print("\n[bold]Agent's response:[/bold]")
    console.print(Markdown(result.output))

    u = result.usage()
    console.print(Rule(style="dim"))
    console.print(
        f"[dim]Tokens — Input: {u.input_tokens} | Output: {u.output_tokens} | Total: {u.total_tokens}[/dim]"
    )

if __name__ == "__main__":
    asyncio.run(main())