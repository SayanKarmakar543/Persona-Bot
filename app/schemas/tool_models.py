from pydantic import BaseModel


class NotificationRequest(BaseModel):
    message: str


class ResumeQuestionRequest(BaseModel):
    question: str
