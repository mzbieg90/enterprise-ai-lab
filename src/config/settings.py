from dataclasses import dataclass
import os
@dataclass
class LoggingSettings:
    level: str


@dataclass
class LLMSettings:
    provider: str
    api_key: str
    model: str


@dataclass
class AISettings:
    temperature: float
    timeout: int
    retry_count: int


@dataclass
class Settings:
    logging: LoggingSettings
    llm: LLMSettings
    ai: AISettings

    @classmethod
    def from_environment(cls):
        errors = []
        llm_provider = os.getenv("LLM_PROVIDER")
        if not llm_provider:
            errors.append("Missing required environment variable: LLM_PROVIDER")
        llm_api_key = os.getenv("LLM_API_KEY")
        if not llm_api_key:
            errors.append("Missing required environment variable: LLM_API_KEY")
        llm_model = os.getenv("LLM_MODEL")
        if not llm_model:
            errors.append("Missing required environment variable: LLM_MODEL")
        ai_temperature = None
        try:
            ai_temperature = float(os.getenv("AI_TEMPERATURE"))
        except (ValueError, TypeError):
            errors.append("AI_TEMPERATURE must be a valid float.")
        ai_timeout = None
        try:
            ai_timeout = int(os.getenv("AI_TIMEOUT"))
        except (ValueError, TypeError):
            errors.append("AI_TIMEOUT must be a valid integer.")
        ai_retry_count = None
        try:
            ai_retry_count = int(os.getenv("AI_RETRY_COUNT"))
        except (ValueError, TypeError):
            errors.append("AI_RETRY_COUNT must be a valid integer.")
            ai_retry_count = None
        logging_level = os.getenv("LOG_LEVEL")
        if not logging_level:
            errors.append("Missing required environment variable: LOG_LEVEL")
        if errors:
            raise ValueError(
                "Invalid configuration:\n- " + "\n- ".join(errors)
                )
        return cls(
            logging=LoggingSettings(level=logging_level),
            llm=LLMSettings(
                provider=llm_provider,
                api_key=llm_api_key,
                model=llm_model
            ),
            ai=AISettings(
                temperature=ai_temperature,
                timeout=ai_timeout,
                retry_count=ai_retry_count
            )
        )