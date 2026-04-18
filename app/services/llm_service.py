from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel

from app.core.config import settings


# Configure client based on provider
if settings.LLM_PROVIDER == "bedrock":
    client = AsyncOpenAI(
        base_url="https://bedrock-mantle.ap-south-1.api.aws/v1",
        api_key=settings.LLM_API_KEY
    )
else:  # openai
    client = AsyncOpenAI(api_key=settings.LLM_API_KEY)

model = OpenAIChatCompletionsModel(
    model=settings.MODEL_NAME,
    openai_client=client
)
