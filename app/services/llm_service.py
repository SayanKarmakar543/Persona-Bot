import logging
from openai import OpenAI, OpenAIError
from app.config import settings

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        self.client = OpenAI(
            api_key=settings.GROQ_API_KEY,
            base_url="https://api.groq.com/openai/v1"
        )

    def chat(self, messages, tools=None):
        try:
            return self.client.chat.completions.create(
                model=settings.GROQ_MODEL,
                messages=messages,
                tools=tools,
                max_tokens=1024,
                timeout=30
            )
        except OpenAIError as e:
            logger.error("LLM API error: %s", e)
            raise
