# Password Strength Checker API

A REST API built with FastAPI that checks the strength of a password.

## Features
- Checks password strength (Weak / Moderate / Strong)
- Validates length, uppercase, lowercase, digits, special characters
- Returns detailed feedback on how to improve the password

## How to Run
```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /check-password | Check password strength |

## Tech Stack
- Python
- FastAPI
- Uvicorn