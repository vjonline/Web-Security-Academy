# Automating Error-Based Blind SQL Injection with Python

A Python script for the **PortSwigger Web Security Academy – Blind SQL Injection with Conditional Errors** lab.

[Lab link](https://portswigger.net/web-security/learning-paths/sql-injection/sql-injection-exploiting-blind-sql-injection-by-triggering-conditional-errors/sql-injection/blind/lab-conditional-errors)

## Overview

In this lab, a database error provides an observable signal when a tested condition is true. The script uses that signal to discover the administrator password one character at a time.

## How It Works

The script:

1. Checks each position of the password in sequence.
2. Tests lowercase letters (`a-z`) and digits (`0-9`).
3. Sends each candidate in the `TrackingId` cookie.
4. Treats an HTTP 500 response as a match and adds that character to the result.
5. Stops if it cannot find a character for a position or a request fails.

## Requirements

- Python 3
- `requests`

Install the dependency:

```bash
pip install -r requirements.txt
```

## Usage

Before running, configure `URL`, `TRACKING_ID`, and `SESSION` in `blind_script.py` with values from your own active lab instance. Keep session cookies private and do not commit them.

Run:

```bash
python blind_script.py
```

The script prints each matching character and the password found so far. The password length and tested character set are configured in the script.

## Disclaimer

This script is for educational use with your own PortSwigger Web Security Academy lab instance. Do not run it against systems without explicit authorization.
