
import argparse
import platform
from unittest import result

from app import display_environment
from services.math_service import divide

from config.settings import Settings, LoggingSettings, AzureSettings, AISettings

def main():
    settings = Settings(
    logging=LoggingSettings(level="INFO"),
    azure=AzureSettings(
        endpoint="https://...",
        api_key="dummy-key",
        deployment="gpt-4.1-mini",
    ),
    ai=AISettings(
        temperature=0.2,
        timeout=30,
        retry_count=3,
    ),
)
    parser = argparse.ArgumentParser(
        description="Enterprise AI Lab"
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Display Python version."
    )

    args = parser.parse_args()

    if args.version:
        print(platform.python_version())
    else:
        try:
            result = divide(10, 0)
            print(f"Result: {result}")
        except ZeroDivisionError:
            print("Cannot divide by zero.")

        display_environment()


if __name__ == "__main__":
    main()