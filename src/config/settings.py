from dataclasses import dataclass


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