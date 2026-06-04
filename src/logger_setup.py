import logging
import sys

def setup_logging(log_file: str) -> logging.Logger:
    """
    Sets up the Python logging configuration.
    
    Args:
        log_file (str): The path where the log file will be written.
        
    Returns:
        logging.Logger: The configured logger instance.
    """
    logger = logging.getLogger("mlops-task")
    logger.setLevel(logging.DEBUG)
    
    # Avoid adding handlers multiple times if logger already exists
    if not logger.handlers:
        c_handler = logging.StreamHandler(sys.stdout)
        f_handler = logging.FileHandler(log_file)
        
        # Set handler levels
        c_handler.setLevel(logging.INFO)
        f_handler.setLevel(logging.DEBUG)
        
        # Create formatters
        c_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        f_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(module)s - %(funcName)s - %(message)s')
        
        c_handler.setFormatter(c_format)
        f_handler.setFormatter(f_format)
        
        logger.addHandler(c_handler)
        logger.addHandler(f_handler)
        
    return logger
