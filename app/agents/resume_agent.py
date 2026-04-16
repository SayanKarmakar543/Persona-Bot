from pathlib import Path
from agents import Agent

from app.services.llm_service import model
from app.tools.resume_tool import get_resume_summary, get_full_resume


PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "resume_prompt.txt"

resume_agent = Agent(
    name="Resume Agent",
    instructions=PROMPT_PATH.read_text(encoding="utf-8"),
    model=model,
    tools=[
        get_resume_summary,
        get_full_resume,
    ],
)
