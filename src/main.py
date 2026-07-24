
import argparse
import platform
from unittest import result

from app import display_environment
from services.math_service import divide

def main():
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