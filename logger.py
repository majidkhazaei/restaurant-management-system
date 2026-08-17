import logging
import sys


def setup_logger(name: str = "restaurant", level: str = "INFO") -> logging.Logger:
    """Configure and return a logger with console handler and formatted output.

    Args:
        name: The logger name (default: "restaurant").
        level: The logging level (e.g., "DEBUG", "INFO", "WARNING"). Default is "INFO".

    Returns:
        A configured logging.Logger instance.
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    if not logger.handlers:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logger


# Global logger instance for the whole application
logger = setup_logger()