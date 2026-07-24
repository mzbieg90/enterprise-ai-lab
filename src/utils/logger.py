
import logging


def get_logger(name: str) -> logging.Logger:
    """
    Create and configure a logger.

    Args:
        name: Usually __name__ from the calling module.

    Returns:
        Configured logger instance.
    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    
    return logging.getLogger(name)