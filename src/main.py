
import argparse
import platform

from app import display_environment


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
        display_environment()


if __name__ == "__main__":
    main()