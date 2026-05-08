# Linux Log Analyzer

A lightweight DevOps-style log analysis tool built with Python.

## Features

- Recursive directory scanning
- Multi-suffix file filtering
- Log level statistics
- JSON output support
- Modular project structure
- CLI-based workflow
- Pytest test coverage

---

## Project Structure

```text
linux-log-analyzer/
├── linux_log_analyzer/
│   ├── file_scan.py
│   ├── log_analyzer.py
│   └── pipeline.py
│
├── scripts/
│   └── analyze_logs.py
│
├── tests/
│   ├── test_file_scan.py
│   ├── test_log_analyzer.py
│   └── test_pipeline.py
```

---

## Installation

Create virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install editable package:

```bash
pip install -e .
```

---

## Usage

### Scan log files

```bash
python scripts/analyze_logs.py scan \
    --path logs \
    --suffix log
```

### Recursive scan

```bash
python scripts/analyze_logs.py scan \
    --path logs \
    --suffix log txt \
    --recursive
```

### Analyze log statistics

```bash
python scripts/analyze_logs.py stats \
    --path logs \
    --suffix log
```

---

## Example Output

```text
INFO: Analyzed 1 files
INFO: ERROR=1 WARNING=1 INFO=1
```

---

## Tech Stack

- Python 3
- argparse
- logging
- pytest

---

## Future Improvements

- Regex-based log parsing
- Concurrent file analysis
- Docker support
- GitHub Actions CI
- Rich terminal UI