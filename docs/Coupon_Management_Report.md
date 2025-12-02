# Coupon Management System – Assignment Report

## 1. Introduction
This document summarizes the Coupon Management System implemented for the college assignment. The solution consists of:
- A **command-line demo** (`coupon_management.py`) that models coupons, users, assignment, redemption, and reporting in memory.
- A **FastAPI web service** (`main.py`) exposing REST endpoints for the same set of operations with interactive Swagger UI support.

Both implementations rely on an in-memory store so that the behavior is easy to understand, test, and present. All code targets Python 3.14 inside the project virtual environment (`.venv`).

## 2. Functional Requirements & Coverage
| Requirement | Implementation Details |
| --- | --- |
| Create coupons with discount, expiry, status | `Coupon` class in both modules validates unique codes and stores metadata.  FastAPI `POST /coupons/` route enforces uniqueness. |
| Register users | `User` class keeps user info plus assigned coupon codes. FastAPI route `POST /users/`. |
| Assign coupons to users | `CouponManager.assign_coupon_to_user` (CLI) and `POST /assign/` endpoint ensure coupons are unassigned before linking. |
| Redeem coupons | Validates ownership, expiry, and redemption status via `redeem_coupon` logic and FastAPI `POST /redeem/`. |
| Reporting | CLI prints table-style report; FastAPI `GET /report/` returns JSON summarizing code, status, and assignee. |
| Querying entities | FastAPI exposes `GET /coupons/`, `GET /coupons/{code}`, and `GET /users/{user_id}`. |

## 3. System Design Overview
### 3.1 Data Model
- **Coupon**: `code`, `discount`, `expiry_date`, `is_redeemed`, `assigned_to`.
- **User**: `user_id`, `name`, list of coupon codes.

In FastAPI, these models are Pydantic classes to guarantee schema validation for request/response bodies.

### 3.2 Application Flow
1. Admin (or CLI script) creates coupons and registers users.
2. Coupons can be assigned to users as long as they are unassigned.
3. Users redeem coupons (validation covers expiry and duplicate use).
4. Reports enumerate every coupon with current status: Available, Redeemed, Expired.

### 3.3 Technology Stack
- Python 3.14 virtual environment (`.venv`).
- FastAPI + Pydantic + Uvicorn for the REST API.
- Pure Python standard library for CLI demo.

## 4. Setup & Execution
### 4.1 Environment Preparation
```bash
cd /Users/v.saikiranreddy/Desktop/coupon_management
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi pydantic uvicorn
```

### 4.2 CLI Demo (`coupon_management.py`)
```bash
source .venv/bin/activate
python coupon_management.py
```
Expected console output includes assignment steps, redemption results, and a concluding report.

### 4.3 FastAPI Service (`main.py`)
```bash
source .venv/bin/activate
uvicorn main:app --reload
```
- Visit `http://127.0.0.1:8000/docs` for Swagger UI.
- Example workflow using Swagger or curl:
  1. `POST /coupons/` with `{"code":"SAVE10","discount":10,"expiry_date":"2025-12-31"}`
  2. `POST /users/` with `{"user_id":"U001","name":"Alice"}`
  3. `POST /assign/?code=SAVE10&user_id=U001`
  4. `POST /redeem/?code=SAVE10&user_id=U001`
  5. `GET /report/` to verify status

## 5. Testing & Validation
- Manual functional testing performed through CLI output and FastAPI Swagger UI.
- Each FastAPI endpoint returns descriptive HTTP errors (400/404) for invalid states (duplicate codes, missing users, expired coupons, etc.).
- Because the storage is in memory, restarting the server resets the state; this makes testing repeatable.

## 6. Possible Enhancements
1. **Persistence Layer**: integrate SQLite/PostgreSQL to retain coupons and users between runs.
2. **Authentication**: require admin credentials for coupon/user creation.
3. **Advanced Reporting**: add filters (status, user) or CSV/PDF export endpoints.
4. **Background Jobs**: schedule automatic expiry notifications.
5. **Unit Tests**: cover each manager function and endpoint using `pytest` + `httpx`.

## 7. Generating the PDF for Submission
1. Open this markdown file (`docs/Coupon_Management_Report.md`) in VS Code or any editor.
2. Use one of the following options:
   - **VS Code**: install "Markdown PDF" extension → Command Palette → `Markdown PDF: Export (pdf)`.
   - **Pandoc** (recommended):
     ```bash
     pandoc docs/Coupon_Management_Report.md -o Coupon_Management_Report.pdf
     ```
   - **Online converter**: upload the markdown file to any trusted markdown-to-PDF converter.
3. Attach the generated `Coupon_Management_Report.pdf` to your college submission along with project source files.

## 8. Conclusion
The project fulfills all assignment requirements with both a console demo and a FastAPI backend, providing flexibility for demonstrations and future extensions. The accompanying documentation should be converted to PDF and submitted together with the codebase.
