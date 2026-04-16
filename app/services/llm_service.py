from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel

from app.core.config import settings


client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

model = OpenAIChatCompletionsModel(
    model=settings.model_name,
    openai_client=client,
)