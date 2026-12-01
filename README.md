# Broken Function Level Authorization (BFLA) Security Lab

A practical application-security project demonstrating Broken Function Level Authorization (BFLA), unauthorized access to administrative API functions, server-side role verification and automated security testing using Python and Flask.

## Project Overview

This repository contains two Flask applications demonstrating BFLA and its remediation.

The intentionally vulnerable demonstration allows unauthenticated users to invoke an administrative user-creation endpoint.

The corrected application implements session-based authentication and server-side role checks to restrict administrative functionality to authorized administrators.

## Project Objectives

- Understand Broken Function Level Authorization.
- Demonstrate unauthorized access to an administrative API function.
- Understand authentication versus authorization.
- Implement session-based authentication.
- Apply server-side role-based authorization.
- Verify access restrictions using automated tests.
- Document security findings and remediation.

## Project Structure

| File or directory | Purpose |
|---|---|
| `app.py` | Corrected Flask application |
| `vulnerable-demo/app.py` | Intentionally vulnerable demonstration |
| `test_bfla_assessment.py` | Automated before-and-after security tests |
| `DAY19-BFLA-SECURITY-REPORT.md` | Original Day 19 investigation report |
| `evidence/` | Captured test results |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excluded local and generated files |

## Technologies

- Python
- Flask
- Werkzeug password hashing
- Flask sessions
- Role-based access control
- Python unittest
- Git and GitHub

## Understanding the Vulnerability

Broken Function Level Authorization occurs when an application fails to enforce authorization restrictions on functions that should only be available to specific users or roles.

The vulnerable demonstration exposes:

`POST /api/admin/create-user`

It does not verify the identity or administrative privileges of the requester before executing the user-creation function.

Consequently, an unauthenticated request can receive HTTP 201 Created.

## Corrected Application

The corrected application implements:

- Password hashing using Werkzeug.
- Session-based authentication.
- Server-side user-role verification.
- Authentication checks returning HTTP 401.
- Authorization checks returning HTTP 403.
- Administrative user creation returning HTTP 201.
- Logout functionality.
- HttpOnly, Secure and SameSite session-cookie settings.
- A 30-minute permanent session lifetime.

The administrative endpoint checks the authenticated user's role on the server before allowing the operation.

## Demo Accounts

The corrected application contains fictional training accounts:

| Username | Role | Lab password |
|---|---|---|
| alice | user | alicepass |
| bob | support | bobpass |
| admin | admin | adminpass |

These credentials are intentionally included for local training. Never reuse them in production systems.

## Before-and-After Results

| Security scenario | Vulnerable application | Corrected application |
|---|---:|---:|
| Unauthenticated user creates account | 201 | 401 |
| Alice (user) creates account | Not role-protected | 403 |
| Bob (support) creates account | Not role-protected | 403 |
| Administrator creates account | 201 | 201 |

The results demonstrate that the corrected application enforces authentication and administrative authorization for the tested function.

## Installation

Clone the repository:

`git clone https://github.com/darkbytedon/broken-function-level-authorization-lab.git`

Enter the project directory:

`cd broken-function-level-authorization-lab`

Create a virtual environment:

`python3 -m venv .venv`

Activate it on Ubuntu:

`source .venv/bin/activate`

Install dependencies:

`python -m pip install -r requirements.txt`

## Running the Applications

### Corrected application

Set a strong local development secret:

`export FLASK_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"`

Start the corrected application:

`python app.py`

The default application port is 5001.

### Vulnerable demonstration

Open another terminal, activate the virtual environment and run:

`python vulnerable-demo/app.py`

The vulnerable demonstration uses port 5002.

Both applications bind to localhost. The intentionally vulnerable demonstration must never be deployed publicly.

## Automated Security Testing

Run:

`python -m unittest -v test_bfla_assessment.py`

Recorded local result: **7/7 tests passed.**

The tests verify:

1. Unauthenticated access to the vulnerable administrative endpoint.
2. Rejection of unauthenticated access by the corrected application.
3. Denial of administrative functionality to a normal user.
4. Denial of administrative functionality to a support user.
5. Successful administrative user creation.
6. Rejection of incorrect login credentials.
7. Rejection of administrative access after logout.

## Evidence and Technical Report

The `evidence/` directory contains the captured automated test results.

Read [DAY19-BFLA-SECURITY-REPORT.md](DAY19-BFLA-SECURITY-REPORT.md) for the original investigation, remediation and security considerations.

## Security Limitations

This is a controlled educational application, not a production-ready identity or access-management system.

Important limitations include:

- User accounts and created users are stored in memory.
- The Flask development secret has a fallback value and must be replaced through environment configuration.
- Flask's default session cookies are signed, not encrypted.
- Clearing a browser's session cookie does not automatically revoke a previously copied valid cookie.
- CSRF protection is not implemented.
- The Secure cookie setting requires HTTPS for normal browser transmission.
- Production deployment requires an appropriate WSGI server, HTTPS, secure secret management and additional security controls.

Passing the automated tests verifies the scenarios exercised. It does not prove the absence of every possible authorization vulnerability.

## Disclaimer

This is an educational cybersecurity portfolio project using fictional accounts and locally controlled applications.

The intentionally vulnerable demonstration must remain restricted to localhost.

This project is not a client engagement or a production penetration-testing report.

---

**Programme:** 60 Days of Cybersecurity Learning
**Project:** Broken Function Level Authorization Security Investigation
