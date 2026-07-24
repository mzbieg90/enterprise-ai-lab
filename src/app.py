
from system.system_info import get_system_information
from utils.logger import get_logger

logger = get_logger(__name__)

def display_environment():
    logger.info("Displaying environment information")
    info = get_system_information()


    print("=" * 50)
    print("Enterprise AI Lab")
    print("=" * 50)
    print()

    print(f"Python Version : {info['python_version']}")
    print(f"Platform       : {info['platform']}")
    print(f"Architecture   : {info['architecture']}")

    print()
    print("Environment ready.")




