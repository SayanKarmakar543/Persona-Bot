from app.services.resume_service import ResumeService


async def analyze_resume(question: str) -> str:
    resume_text = ResumeService.get_resume_text()

    return f"Question: {question}\n\nResume length: {len(resume_text)} characters"
