from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    # groq_api_key: str | None = None
    # gemini_api_key: str | None = None

    PUSHOVER_USER: str | None = None
    PUSHOVER_TOKEN: str | None = None

    model_name: str = "gpt-4o-mini"

    # Persona Configuration
    OWNER_NAME: str = "Sayan Karmakar"

    # Contact Information
    CONTACT_EMAIL: str = "your_email@example.com"
    CONTACT_LINKEDIN: str = "https://linkedin.com/in/your-profile"
    CONTACT_GITHUB: str = "https://github.com/your-profile"

    # Logging Configuration
    LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    @field_validator("OPENAI_API_KEY")
    @classmethod
    def validate_openai_key(cls, v: str) -> str:
        if not v or v.strip() == "":
            raise ValueError(
                "OPENAI_API_KEY is required. Please set it in your .env file. "
                "Get your API key from: https://platform.openai.com/api-keys"
            )
        if not v.startswith("sk-"):
            raise ValueError(
                "OPENAI_API_KEY appears to be invalid. It should start with 'sk-'"
            )
        return v

    @field_validator("model_name")
    @classmethod
    def validate_model_name(cls, v: str) -> str:
        valid_models = [
            "gpt-4o",
            "gpt-4o-mini",
            "gpt-4-turbo",
            "gpt-4",
            "gpt-3.5-turbo",
        ]
        if v not in valid_models:
            raise ValueError(
                f"Invalid model_name: {v}. Valid options are: {', '.join(valid_models)}"
            )
        return v

    @field_validator("LOG_LEVEL")
    @classmethod
    def validate_log_level(cls, v: str) -> str:
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        v_upper = v.upper()
        if v_upper not in valid_levels:
            raise ValueError(
                f"Invalid LOG_LEVEL: {v}. Valid options are: {', '.join(valid_levels)}"
            )
        return v_upper


settings = Settings()