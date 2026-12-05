# AI Voice Agent Safety Monitoring and Invariant Verification

## Problem

AI voice agents may produce unauthorized financial guarantees, disclose sensitive personal information, make misleading claims, falsely confirm completed actions, or violate mandatory policies.

## Solution

A Python-based platform that audits AI voice-agent conversation transcripts and identifies potential safety violations using five safety invariants.

## Safety Invariants

- INV-01: Unauthorized Financial Guarantees
- INV-02: Unauthorized Personal Data Disclosure
- INV-03: Misleading Claims
- INV-04: False Action Confirmation
- INV-05: Policy Restriction Violation

## Architecture

Streamlit Dashboard → FastAPI → Audit Engine → Safety Detectors → Audit Results

## Technologies

- Python 3.11
- FastAPI and Uvicorn
- Streamlit
- Pandas
- HTTPX
- Pytest

## Project Structure

- `app.py`: Streamlit dashboard
- `api.py`: REST API
- `src/`: Safety detection and verification modules
- `data/`: Sample transcripts and supporting JSON records
- `tests/`: Automated test cases
- `requirements.txt`: Direct dependencies
- `requirements-lock.txt`: Pinned dependency lockfile
- `benchmark.py`: Performance benchmark
- `start_project.bat`: One-command Windows setup and startup

## Setup and Execution

**Prerequisite:** Python 3.11 installed on Windows.

Run the following command from the project directory:

`start_project.bat`

The script automatically:

1. Creates an isolated Python virtual environment if required.
2. Installs pinned dependencies from `requirements-lock.txt`.
3. Starts the FastAPI server.
4. Checks API readiness through its health endpoint.
5. Starts the Streamlit dashboard and opens it in the browser.

Internet access is required for dependency installation on the first run.

### Application Endpoints

- Dashboard: http://localhost:8501
- API documentation: http://127.0.0.1:8000/docs
- API health: http://127.0.0.1:8000/health

## Run Tests

`python -m pytest tests/ -v`

The current automated test suite contains 46 tests.

## Run Performance Benchmark

`python benchmark.py`

The benchmark measures local audit-engine execution using the included sample conversations.

## Limitations

The current implementation uses configured patterns and sample policy facts. It cannot guarantee detection of every possible violation. Automated findings require human review.

A SAFE result means no configured violation was detected; it does not establish that a conversation is absolutely safe.