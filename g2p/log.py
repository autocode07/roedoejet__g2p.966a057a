"""
    Error Log

"""

import logging
import os

import coloredlogs  # type: ignore

FIELD_STYLES = dict(
    levelname=dict(color="green"),
)


def setup_logger(name):
    """Create logger and configure with cool colors!"""
    # Create logger
    logger = logging.getLogger(name)
    
    # Set logging level to DEBUG to capture all log levels
    logger.setLevel(logging.DEBUG)
    
    # Create console handler and set level
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    
    # Create formatter with detailed format
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    
    # Add console handler to logger
    logger.addHandler(console_handler)
    
    # Configure colored logs
    coloredlogs.install(level='DEBUG', logger=logger, field_styles=FIELD_STYLES)
    
    return logger


LOGGER = setup_logger("root")
