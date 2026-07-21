import argparse
import platform


def display_environment():
    """Display information about the current Python environment."""

    print("=" * 50)
    print("Enterprise AI Lab")
    print("=" * 50)
    print()

    print(f"Python Version : {platform.python_version()}")
    print(f"Platform       : {platform.system()}")
    print(f"Architecture   : {platform.machine()}")

    print()
    print("Environment successfully initialized.")
    print("Ready for development.")


def main():
    parser = argparse.ArgumentParser(
        description="Enterprise AI Lab"
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Display Python version only."
    )

    args = parser.parse_args()

    if args.version:
        print(platform.python_version())
    else:
        display_environment()


if __name__ == "__main__":
    main()