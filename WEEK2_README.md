
# FileWatch – File Integrity Monitor

## Overview

FileWatch is a Python-based File Integrity Monitoring
(FIM) tool that detects changes in files using SHA-256
hashing.

It helps identify unauthorized or unexpected changes
in a monitored directory.

## Week 1 – SHA-256 Hashing

- Implemented SHA-256 file hashing.
- Used Python hashlib.
- Read files in binary chunks.
- Generated unique file hashes.

## Week 2 – File Change Detection

- Scanned folders using os.walk().
- Included nested subdirectories.
- Saved file hashes in baseline.json.
- Used JSON for storing baseline data.
- Compared current and previous snapshots.
- Detected added, modified and deleted files.

## Project Structure

filewatch.py
test_filewatch.py
README.md
test_folder/

## Requirements

- Python 3
- pytest

## Usage

Create a baseline:

python3 filewatch.py baseline test_folder

Check for changes:

python3 filewatch.py check test_folder

Run tests:

python3 -m pytest -v

## Features

- SHA-256 hashing
- Recursive folder scanning
- JSON baseline storage
- Added file detection
- Modified file detection
- Deleted file detection
- Automated pytest testing

## Testing

The project includes five pytest tests covering:

1. File hashing
2. Snapshot creation
3. Nested folder scanning
4. Baseline saving and loading
5. Added, modified and deleted file detection

## Technologies

- Python
- hashlib
- os
- json
- argparse
- pytest

## Disclaimer

This project is developed for educational
and authorized file integrity monitoring.

## Project Screenshots

### 1. Baseline Creation
![Baseline Creation](screenshots/baseline.jpeg)

### 2. File Change Detection
![Change Detection](screenshots/change-detection1.jpeg)
![Change Detection](screenshots/change-detection2.jpeg)

### 3. Pytest Results
![Pytest Results](screenshots/pytest-results.jpeg)

### 4. JSON Baseline
![JSON Baseline](screenshots/baseline-json.jpeg)

---
## Project Evidence

The screenshots above demonstrate the actual
execution and testing of the FileWatch tool.
