# data_extraction

Reads customer CSV files, cleans and validates the rows, and writes JSON output.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env  -> then edit values
```

## Run
```bash
PYTHONPATH=src python -m data_extraction.main     # Windows PowerShell: $env:PYTHONPATH="src"; python -m data_extraction.main
pytest                                            # results saved to test_results/
```

## Layout
```
config/        shared settings (config.yaml, logging.yaml); *.local.yaml is ignored
data/sample/   small committed sample data; data/raw & data/processed are ignored
src/           application code
tests/         pytest tests
test_results/  generated test reports (ignored)
```
