from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator


class Settings(BaseSettings):
    # LLM Configuration
    LLM_PROVIDER: str  # Options: "openai" or "bedrock"
    LLM_API_KEY: str

    PUSHOVER_USER: str | None = None
    PUSHOVER_TOKEN: str | None = None

    MODEL_NAME: str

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

    @field_validator("LLM_PROVIDER")
    @classmethod
    def validate_provider(cls, v: str) -> str:
        valid_providers = ["openai", "bedrock"]
        v_lower = v.lower()
        if v_lower not in valid_providers:
            raise ValueError(
                f"Invalid LLM_PROVIDER: {v}. Valid options are: {', '.join(valid_providers)}"
            )
        return v_lower

    @field_validator("LLM_API_KEY")
    @classmethod
    def validate_api_key(cls, v: str) -> str:
        if not v or v.strip() == "":
            raise ValueError(
                "LLM_API_KEY is required. Please set it in your .env file."
            )
        return v

    @field_validator("MODEL_NAME")
    @classmethod
    def validate_model_name(cls, v: str) -> str:
        valid_models = [
            "gpt-4o",
            "gpt-4o-mini",
            "gpt-4-turbo",
            "gpt-4",
            "gpt-3.5-turbo",
            "openai.gpt-oss-120b",
        ]
        if v not in valid_models:
            raise ValueError(
                f"Invalid MODEL_NAME: {v}. Valid options are: {', '.join(valid_models)}"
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