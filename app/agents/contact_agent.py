from pathlib import Path
from agents import Agent

from app.services.llm_service import model
from app.tools.contact_tool import get_contact_information


PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "contact_prompt.txt"

contact_agent = Agent(
    name="Contact Agent",
    instructions=PROMPT_PATH.read_text(encoding="utf-8"),
    model=model,
    tools=[get_contact_information],
)
