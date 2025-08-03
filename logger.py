import logging
from config import LOG_FILE

def setup_logger():
    """Set up minimal logging for the bot - only important events go to file."""
    logger = logging.getLogger('SATTutorBot')
    logger.setLevel(logging.INFO)
    
    # Create file handler - only for important events
    fh = logging.FileHandler(LOG_FILE)
    fh.setLevel(logging.WARNING)  # Only warnings and errors to file
    
    # Create console handler for debug info
    ch = logging.StreamHandler()
    ch.setLevel(logging.DEBUG)

    # Create formatter
    file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    console_formatter = logging.Formatter('🔍 %(levelname)s: %(message)s')
    
    fh.setFormatter(file_formatter)
    ch.setFormatter(console_formatter)
    
    # Add handlers to logger
    logger.addHandler(fh)
    logger.addHandler(ch)
    
    return logger

logger = setup_logger()

def log_terminal(message, level="INFO"):
    """Log message to terminal with emoji indicators"""
    emoji_map = {
        "INFO": "ℹ️",
        "SUCCESS": "✅", 
        "WARNING": "⚠️",
        "ERROR": "❌",
        "DEBUG": "🔍"
    }
    print(f"{emoji_map.get(level, 'ℹ️')} {message}")