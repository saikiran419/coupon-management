# Coupon Management System

Comprehensive coupon management assignment implemented in Python with two entry points:

1. `coupon_management.py`: simple in-memory manager and command-line style demo.
2. `main.py`: FastAPI service that exposes coupon/user management over HTTP.

Both implementations share the same core responsibilities—create coupons, register users, assign coupons, redeem them, and generate status reports.

## Features
- Coupon lifecycle: creation, assignment, redemption, expiry checks, status reporting.
- User lifecycle: registration, coupon tracking, per-user redemption validation.
- FastAPI backend with interactive Swagger UI (`/docs`).
- All data lives in memory for clarity; restart the process to reset state.

## Project Structure
```
.
├── coupon_management.py   # CLI/demo script (runs immediately when executed)
├── main.py                # FastAPI application
└── README.md              # This guide
```

## Requirements
- Python 3.11+ (repo uses Python 3.14 via `.venv`).
- Virtual environment located at `.venv`; use it to ensure FastAPI/Pydantic/Uvicorn are available.

## Setup
```bash
cd /Users/v.saikiranreddy/Desktop/coupon_management
source .venv/bin/activate  # use your shell's "source" or "." builtin
pip install fastapi pydantic uvicorn  # only if packages missing
```

## Running the CLI Demo
```bash
/Users/v.saikiranreddy/Desktop/coupon_management/.venv/bin/python coupon_management.py
```
This prints assignment operations (coupon creation, assignment, redemptions, and final report) to stdout.

## Running the FastAPI Server
```bash
cd /Users/v.saikiranreddy/Desktop/coupon_management
source .venv/bin/activate
uvicorn main:app --reload
```
- Service listens on `http://127.0.0.1:8000`.
- Swagger UI at `http://127.0.0.1:8000/docs` (try endpoints without writing client code).

## API Reference
| Method | Path             | Description                               |
| ------ | ---------------- | ----------------------------------------- |
| POST   | `/coupons/`      | Create a coupon (unique `code` required). |
| GET    | `/coupons/`      | List all coupons with current status.     |
| GET    | `/coupons/{code}`| Fetch a single coupon by code.            |
| POST   | `/users/`        | Register a user (`user_id` must be unique).|
| GET    | `/users/{id}`    | Retrieve a user and their coupon codes.   |
| POST   | `/assign/`       | Assign an unassigned coupon to a user.    |
| POST   | `/redeem/`       | Redeem a coupon assigned to a user.       |
| GET    | `/report/`       | High-level coupon status report.          |

### Sample Payloads
- **Create coupon** (`POST /coupons/`):
```json
{
  "code": "SAVE10",
  "discount": 10,
  "expiry_date": "2025-12-31"
}
```
- **Register user** (`POST /users/`):
```json
{
  "user_id": "U001",
  "name": "Alice"
}
```
- **Assign coupon** (`POST /assign/?code=SAVE10&user_id=U001`)
- **Redeem coupon** (`POST /redeem/?code=SAVE10&user_id=U001`)

## Notes & Next Steps
- Because storage is in-memory, consider wiring a database (SQLite/PostgreSQL) if persistence is required.
- Add authentication/authorization if multiple roles will manage coupons.
- Expand reporting with filters (e.g., `/report?status=expired`) or pagination if data volume grows.

Happy coding!
