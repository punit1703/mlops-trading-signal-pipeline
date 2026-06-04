import pandas as pd
import numpy as np
from src.exceptions import DataValidationError, ProcessingError

def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Loads OHLCV dataset from a CSV file into a pandas DataFrame.
    
    Args:
        file_path (str): The path to the CSV file.
        
    Returns:
        pd.DataFrame: The loaded dataset containing at least a 'close' column.
        
    Raises:
        DataValidationError: If the file is invalid CSV, empty, or missing required columns.
    """
    try:
        df = pd.read_csv(file_path)
    except pd.errors.EmptyDataError:
        raise DataValidationError(f"Dataset file is empty or invalid CSV: {file_path}")
    except pd.errors.ParserError:
        raise DataValidationError(f"Invalid CSV format in {file_path}")
    except Exception as e:
        raise DataValidationError(f"Error reading dataset {file_path}: {str(e)}")
        
    if df.empty:
        raise DataValidationError(f"Dataset file contains no data rows: {file_path}")
        
    if "close" not in df.columns:
        raise DataValidationError("Required column 'close' is missing from the dataset.")
        
    return df

def compute_rolling_mean(close_prices: pd.Series, window: int) -> pd.Series:
    """
    Computes the rolling mean of the close prices.
    
    Args:
        close_prices (pd.Series): The series of close prices.
        window (int): The window size for the rolling mean.
        
    Returns:
        pd.Series: The computed rolling mean.
        
    Raises:
        ProcessingError: If input is not a pandas Series.
    """
    if not isinstance(close_prices, pd.Series):
        raise ProcessingError("close_prices must be a pandas Series.")
    return close_prices.rolling(window=window).mean()

def generate_signals(close_prices: pd.Series, rolling_mean: pd.Series) -> pd.Series:
    """
    Generates trading signals based on close prices and rolling mean.
    Produces signal 1 if close > rolling_mean, otherwise 0.
    NaN values in rolling_mean evaluate to 0.
    
    Args:
        close_prices (pd.Series): The series of close prices.
        rolling_mean (pd.Series): The series of rolling mean values.
        
    Returns:
        pd.Series: Binary signals (1 or 0) as a pandas Series.
    """
    signals = np.where(close_prices > rolling_mean, 1, 0)
    return pd.Series(signals, index=close_prices.index)
