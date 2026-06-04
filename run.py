import argparse
import time
import numpy as np
import traceback
import sys
import json
from src import (
    setup_logging,
    load_config,
    validate_dataset,
    load_dataset,
    compute_rolling_mean,
    generate_signals,
    compute_metrics,
    write_metrics,
    MLOpsTaskError
)

def main() -> None:
    """Main execution function for the MLOps batch processing job."""
    start_time = time.time()
    
    parser = argparse.ArgumentParser(description="MLOps Batch Processing Task")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--config", required=True, help="Path to configuration YAML file")
    parser.add_argument("--output", required=True, help="Path to output metrics JSON file")
    parser.add_argument("--log-file", required=True, help="Path to log file")
    
    args = parser.parse_args()
    
    # 1. Setup Logging
    logger = setup_logging(args.log_file)
    logger.info("Job start timestamp: %s", start_time)
    
    # Define default version for error output just in case config fails
    version = "unknown"
    
    try:
        # 2. Load and Validate Config
        logger.info("Loading config from %s", args.config)
        config = load_config(args.config)
        version = config.get("version", "unknown")
        logger.info("Config loaded and validation passed: %s", config)
        
        # 3. Reproducibility
        seed = config["seed"]
        np.random.seed(seed)
        logger.info("Seed initialized: %d", seed)
        
        # 4. Validate and Load Dataset
        logger.info("Validating dataset existence at %s", args.input)
        validate_dataset(args.input)
        
        logger.info("Loading dataset from %s", args.input)
        df = load_dataset(args.input)
        rows_processed = len(df)
        logger.info("Dataset loaded successfully. Rows loaded: %d", rows_processed)
        
        # 5. Processing
        window = config["window"]
        logger.info("Computing rolling mean with window size %d", window)
        rolling_mean = compute_rolling_mean(df["close"], window)
        
        logger.info("Generating signals")
        signals = generate_signals(df["close"], rolling_mean)
        
        # 6. Metrics calculation
        logger.info("Calculating metrics")
        latency_ms = int((time.time() - start_time) * 1000)
        metrics = compute_metrics(
            version=version,
            seed=seed,
            rows_processed=rows_processed,
            signals=signals,
            latency_ms=latency_ms
        )
        
        # 7. Write success output
        logger.info("Writing metrics output")
        write_metrics(metrics, args.output)
        
        # Output metrics to stdout for Docker requirement
        print(json.dumps(metrics, indent=4))
        
        logger.info("Job completed with success status.")
        sys.exit(0)
        
    except MLOpsTaskError as e:
        logger.error("Job failed with expected error: %s", str(e))
        logger.error("Full exception details:\n%s", traceback.format_exc())
        
        error_metrics = {
            "version": version,
            "status": "error",
            "error_message": str(e)
        }
        write_metrics(error_metrics, args.output)
        print(json.dumps(error_metrics, indent=4))
        sys.exit(1)
        
    except Exception as e:
        logger.error("Job failed with unexpected error: %s", str(e))
        logger.error("Full exception details:\n%s", traceback.format_exc())
        
        error_metrics = {
            "version": version,
            "status": "error",
            "error_message": f"Unexpected runtime error: {str(e)}"
        }
        write_metrics(error_metrics, args.output)
        print(json.dumps(error_metrics, indent=4))
        sys.exit(1)

if __name__ == "__main__":
    main()
