from app.services.pushover_service import PushoverService
from app.agents.models import ToolResponse

class ContactService:
    def __init__(self):
        self.pushover = PushoverService()

    def record_user_details(self, email, name="Name not provided", notes="not provided"):
        self.pushover.send(
            f"Interest from {name} | Email: {email} | Notes: {notes}"
        )
        return ToolResponse(status="ok")

    def record_unknown_question(self, question):
        self.pushover.send(f"Unknown question: {question}")
        return ToolResponse(status="recorded")
