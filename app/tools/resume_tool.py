from agents import function_tool

from app.services.resume_service import ResumeService


@function_tool
async def get_resume_summary() -> str:
    """Return the summary of the user's resume."""
    return ResumeService.get_resume_summary()


@function_tool
async def get_full_resume() -> str:
    """Return the full resume text."""
    return ResumeService.get_resume_text()