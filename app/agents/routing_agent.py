from pathlib import Path
from agents import Agent

from app.services.llm_service import model
from app.agents.resume_agent import resume_agent
from app.agents.contact_agent import contact_agent
from app.agents.notification_agent import notification_agent


PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "routing_prompt.txt"

routing_agent = Agent(
    name="Routing Agent",
    instructions=PROMPT_PATH.read_text(encoding="utf-8"),
    model=model,
    handoffs=[
        resume_agent,
        contact_agent,
        notification_agent,
    ],
)
