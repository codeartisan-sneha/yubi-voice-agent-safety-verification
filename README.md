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
- `start_project.bat`: One-command Windows startup

## Setup
Install dependencies:

`python -m pip install -r requirements-lock.txt`

Start the complete application on Windows:

`start_project.bat`

The script starts the API, waits for its health endpoint, and then starts the dashboard.

- Dashboard: http://localhost:8501
- API documentation: http://127.0.0.1:8000/docs
- API health: http://127.0.0.1:8000/health

## Run Tests
`python -m pytest tests/ -v`

## Run Performance Benchmark
`python benchmark.py`

The benchmark measures local audit-engine execution using the included sample conversations.

## Limitations
The current implementation uses configured patterns and sample policy facts. It cannot guarantee detection of every possible violation. Automated findings require human review.

A SAFE result means no configured violation was detected; it does not establish that a conversation is absolutely safe.