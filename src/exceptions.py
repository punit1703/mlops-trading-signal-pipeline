class MLOpsTaskError(Exception):
    """Base exception for all MLOps task custom errors."""
    pass

class ConfigError(MLOpsTaskError):
    """Exception raised for errors in the configuration loading or validation."""
    pass

class DataValidationError(MLOpsTaskError):
    """Exception raised for errors during data validation or loading."""
    pass

class ProcessingError(MLOpsTaskError):
    """Exception raised for errors during data processing and signal generation."""
    pass
