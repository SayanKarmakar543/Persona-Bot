from pathlib import Path
from agents import Agent

from app.services.llm_service import model
from app.agents.routing_agent import routing_agent


PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "system_prompt.txt"

chat_agent = Agent(
    name="Persona Bot",
    instructions=PROMPT_PATH.read_text(encoding="utf-8"),
    model=model,
    handoffs=[routing_agent],
)