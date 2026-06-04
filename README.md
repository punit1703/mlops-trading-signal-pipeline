# MLOps Batch Processing Project

## 1. Project Overview
This project is a complete production-ready Python MLOps batch processing job. It performs deterministic and observable data processing on OHLCV market data to generate trading signals based on a moving average crossover strategy. It meets high-quality code standards with comprehensive logging, metrics collection, configuration management, and Dockerization.

## 2. Features
- **Deterministic Execution:** Utilizes configurable seeds to ensure consistency across multiple runs.
- **Config-Driven:** Easy modifications to parameters like the rolling window length or seed without editing code via `config.yaml`.
- **Validation-First:** Robust parsing with multi-layer validation handles file anomalies gracefully before processing.
- **Structured Metrics & Logging:** Automates collection of important performance and data metrics and exports clear structured JSON and robust execution logs.
- **Containerized for Reproducibility:** Ships with a zero-setup `Dockerfile` targeting out-of-the-box execution parity.

## 3. Architecture
The code adheres to single responsibility functions to isolate configuration loading, input validation, data processing (generating signals from rolling mean computations), metrics output, and detailed structured logging. Execution is bundled natively in `run.py`.

## 4. Folder Structure
```
mlops-task/
│
├── run.py                 # Main orchestration executable script
├── config.yaml            # YAML configuration definitions
├── data.csv               # OHLCV market data input
├── requirements.txt       # App dependencies
├── Dockerfile             # Container instructions
├── README.md              # Project documentation
├── metrics.json           # Execution metrics output target
├── run.log                # Execution logging target
│
└── src/                   # Main library code
    ├── __init__.py        
    ├── config_loader.py   # Code for loading YAML files
    ├── validator.py       # Configuration and dataset validation logic
    ├── processor.py       # Computation (Rolling mean, OHLCV parsing, Signal)
    ├── metrics.py         # Standardized metric outputs
    ├── logger_setup.py    # Python logging standardization
    └── exceptions.py      # Custom base exceptions
```

## 5. Installation
Ensure Python 3.9+ is installed.
```bash
pip install -r requirements.txt
```

## 6. Local Execution
Run the job via standard Python command executing the entrypoint:
```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

## 7. Docker Build
To build the Docker image locally, navigate to the directory and run:
```bash
docker build -t mlops-task .
```

## 8. Docker Run
To run the resulting execution out of the box in the container, run:
```bash
docker run --rm mlops-task
```

## 9. Sample Success Output
Output in `metrics.json`:
```json
{
    "version": "v1",
    "rows_processed": 10,
    "metric": "signal_rate",
    "value": 0.4,
    "latency_ms": 12,
    "seed": 42,
    "status": "success"
}
```

## 10. Sample Error Output
Output in `metrics.json` if configuration validation fails:
```json
{
    "version": "unknown",
    "status": "error",
    "error_message": "Missing required configuration keys: {'window'}"
}
```

## 11. Logging Explanation
Logs are tracked both locally to `sys.stdout` and deeply into `run.log`. Logs contain:
- Execution Timestamps.
- Config and dependency loading statuses.
- Validation checks execution.
- High-level job lifecycle reporting and step tracing (rolling mean calc, writing artifacts).
- Success and Failure paths fully traced with tracebacks inside the log file.

## 12. Validation Rules
- **Configuration**: Must contain `seed` (int), `window` (positive int), and `version` (string).
- **Dataset**: `input` must point to an existing, accessible CSV. Must not be empty, must be a readable format by pandas, and must contain at least the `close` column.
- Errors during validations directly route to raising predefined custom Exceptions like `ConfigError` and `DataValidationError`.

## 13. Assumptions
- Output structures follow the predefined metrics interface.
- Output formats generated via stdout when in Docker runtime directly proxy `metrics.json` contents for easier pipeline hooking.

## 14. Troubleshooting
- `FileNotFoundError`: Check exact directory mappings and if files exist in the invocation directory.
- `Docker daemon error`: Ensure Docker is running and your current shell has the correct context.
- For processing exceptions, inspect the output in `run.log` or error prints from terminal pointing towards exactly the faulty row or constraint.
