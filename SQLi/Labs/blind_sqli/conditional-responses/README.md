# Automating Boolean-Based Blind SQL Injection with Python

A Python script to automate character-by-character password extraction using Boolean-based blind SQL injection.

Developed while solving the **PortSwigger Web Security Academy – Blind SQL Injection with Conditional Responses** lab.  
[Lab Link](https://portswigger.net/web-security/learning-paths/sql-injection/sql-injection-exploiting-blind-sql-injection-by-triggering-conditional-responses/sql-injection/blind/lab-conditional-responses#)

## Overview

Boolean-based blind SQL injection is a technique where an attacker infers information from a database by observing differences in application responses to TRUE and FALSE SQL conditions.

In this lab, the application returns a `Welcome back!` message when an injected condition evaluates to TRUE.

Instead of manually testing individual characters using Burp Suite Intruder, this script automates the process using Python and the `requests` library.

## How It Works

The script performs the following operations:

1. Iterates through each position of the administrator's password.
2. Tests lowercase alphabetic characters (`a-z`) and digits (`0-9`).
3. Constructs an SQL injection payload for each candidate character.
4. Sends an HTTP request with the modified `TrackingId` cookie.
5. Checks the HTTP response for the string `Welcome back!`.
6. Records the matching character and moves to the next position.

## Requirements

- Python 3
- requests

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Configure the following values in the script:

- Lab URL
- TrackingId cookie
- Session cookie
- Password length

Run:

```bash
python blind_sqli.py
```

The script prints each discovered character and progressively reconstructs the password.

## Disclaimer

This script was developed for educational purposes while solving a PortSwigger Web Security Academy lab.

Use it only against intentionally vulnerable applications and environments where you have explicit authorization.