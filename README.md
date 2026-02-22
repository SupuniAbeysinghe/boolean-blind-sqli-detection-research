## Phone Store - Vulnerable Flask Application for SQL Injection Research

This is a simple, intentionally vulnerable e-commerce style **phone store** web application
built with **Flask** and **MySQL**. It is designed specifically for research on:

> **Comparative Analysis of Rule-Based and Machine Learning Approaches for Boolean-Based Blind SQL Injection Detection**

### Features

- **Home page** listing phones from the database (visible only after login)
- **Search bar** to search phones by name (implemented with a **safe, parameterized query**)
- **Login page** using an **intentionally vulnerable SQL query**:
  - `SELECT * FROM users WHERE username='{username}' AND password='{password}'`
- **Admin dashboard** showing "Welcome Admin" message after successful login

### ⚠️ WARNING

This application contains a **deliberate SQL Injection vulnerability** in the login
functionality. **Do NOT deploy this application to the internet or any production system.**
Use it only in a controlled research or lab environment.

---


## Research Purpose

This application is designed for testing and comparing:
- **Rule-based detection** methods for SQL injection
- **Machine learning approaches** for detecting boolean-based blind SQL injection attacks

The login endpoint intentionally uses string concatenation in SQL queries to enable SQL injection research.

---

## License

This project is for research purposes only.

---

