from pathlib import Path
from agents import Agent

from app.services.llm_service import model
from app.tools.notification_tool import send_notification


PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "notification_prompt.txt"

notification_agent = Agent(
    name="Notification Agent",
    instructions=PROMPT_PATH.read_text(encoding="utf-8"),
    model=model,
    tools=[send_notification],
)
