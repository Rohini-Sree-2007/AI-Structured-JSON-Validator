# AI Structured JSON Output Validator

## Project Overview
This project is a Python application that validates AI-generated JSON responses using Pydantic. It checks data types, detects missing and extra fields, and attempts to repair invalid data.

## Technologies Used
- Python 3
- Pydantic
- JSON
- Unittest

## Features
1. Validates JSON data.
2. Checks strict data types.
3. Detects missing fields.
4. Rejects extra fields.
5. Attempts automatic data repair.
6. Retries validation after repair.
7. Includes automated unit testing.

## Project Structure
```text
Internship/
├── main.py
├── requirements.txt
├── test_main.py
└── README.md
```

## Installation

Install the required package:

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python main.py
```

## Run Automated Tests

```bash
python -m unittest test_main -v
```

## Test Results
Four automated tests passed successfully:
- Valid data
- Invalid age
- Missing field
- Extra field

## Conclusion
This project demonstrates how Pydantic can validate AI-generated structured data and how invalid data can be detected and repaired through Python.
