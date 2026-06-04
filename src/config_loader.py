import yaml
from typing import Dict, Any
from src.exceptions import ConfigError
from src.validator import validate_config

def load_config(config_path: str) -> Dict[str, Any]:
    """
    Loads configuration from a YAML file.
    
    Args:
        config_path (str): The path to the YAML configuration file.
        
    Returns:
        Dict[str, Any]: The loaded configuration dictionary.
        
    Raises:
        ConfigError: If the file is not found, has invalid YAML format, or fails validation.
    """
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
            
            if config is None:
                raise ConfigError(f"Configuration file {config_path} is empty or invalid.")
                
            validate_config(config)
            return config
            
    except FileNotFoundError:
        raise ConfigError(f"Configuration file not found: {config_path}")
    except yaml.YAMLError as e:
        raise ConfigError(f"Invalid YAML structure in {config_path}: {str(e)}")
