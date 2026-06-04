import json
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger("mlops-task")

def compute_metrics(
    version: str,
    seed: int,
    rows_processed: int,
    signals: 'pd.Series',
    latency_ms: int
) -> Dict[str, Any]:
    """
    Computes the final structured metrics.
    
    Args:
        version (str): The configuration version.
        seed (int): The seed used for reproducible processing.
        rows_processed (int): The number of rows processed.
        signals (pd.Series): The generated signals series.
        latency_ms (int): The execution latency in milliseconds.
        
    Returns:
        Dict[str, Any]: A dictionary containing the standard metrics output.
    """
    signal_rate = float(signals.mean()) if rows_processed > 0 else 0.0
    
    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }
    return metrics

def write_metrics(metrics: Dict[str, Any], output_path: str) -> None:
    """
    Writes metrics dictionary to a structured JSON file.
    
    Args:
        metrics (Dict[str, Any]): The metrics to record.
        output_path (str): The destination file path.
    """
    try:
        with open(output_path, 'w') as f:
            json.dump(metrics, f, indent=4)
        logger.info(f"Metrics successfully written to {output_path}")
    except Exception as e:
        logger.error(f"Failed to write metrics to {output_path}: {e}")
