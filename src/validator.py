import os
from typing import Dict, Any
from src.exceptions import ConfigError, DataValidationError

def validate_config(config: Dict[str, Any]) -> None:
    """
    Validates the configuration dictionary based on required keys and types.
    
    Args:
        config (Dict[str, Any]): The loaded configuration dictionary.
        
    Raises:
        ConfigError: If configuration is invalid or missing required keys.
    """
    if not isinstance(config, dict):
        raise ConfigError("Configuration must be a dictionary.")
        
    required_keys = {"seed", "window", "version"}
    missing_keys = required_keys - set(config.keys())
    if missing_keys:
        raise ConfigError(f"Missing required configuration keys: {missing_keys}")
        
    if not isinstance(config["seed"], int):
        raise ConfigError("'seed' must be an integer.")
        
    if not isinstance(config["window"], int) or config["window"] <= 0:
        raise ConfigError("'window' must be a positive integer.")
        
    if not isinstance(config["version"], str):
        raise ConfigError("'version' must be a string.")

def validate_dataset(file_path: str) -> None:
    """
    Validates the dataset CSV file existence, type, and read permissions.
    
    Args:
        file_path (str): The path to the dataset CSV file.
        
    Raises:
        DataValidationError: If the dataset file does not exist, is not a file, 
                           is unreadable, or is empty on disk.
    """
    if not os.path.exists(file_path):
        raise DataValidationError(f"Dataset file not found: {file_path}")
    if not os.path.isfile(file_path):
        raise DataValidationError(f"Dataset path is not a file: {file_path}")
    if not os.access(file_path, os.R_OK):
        raise DataValidationError(f"Dataset file is not readable: {file_path}")
    if os.path.getsize(file_path) == 0:
        raise DataValidationError(f"Dataset file is empty: {file_path}")
