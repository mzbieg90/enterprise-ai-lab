from dataclasses import dataclass
import os
@dataclass
class LoggingSettings:
    level: str


@dataclass
class AzureSettings:
    endpoint: str
    api_key: str
    deployment: str


@dataclass
class AISettings:
    temperature: float
    timeout: int
    retry_count: int


@dataclass
class Settings:
    logging: LoggingSettings
    azure: AzureSettings
    ai: AISettings

    @classmethod
    def from_environment(cls):
        errors = []
        azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        if not azure_endpoint:
            errors.append("Missing required environment variable: AZURE_OPENAI_ENDPOINT")
        azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
        if not azure_api_key:
            errors.append("Missing required environment variable: AZURE_OPENAI_API_KEY")
        azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
        if not azure_deployment:
            errors.append("Missing required environment variable: AZURE_OPENAI_DEPLOYMENT")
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
            azure=AzureSettings(
                endpoint=azure_endpoint,
                api_key=azure_api_key,
                deployment=azure_deployment
            ),
            ai=AISettings(
                temperature=ai_temperature,
                timeout=ai_timeout,
                retry_count=ai_retry_count
            )
        )