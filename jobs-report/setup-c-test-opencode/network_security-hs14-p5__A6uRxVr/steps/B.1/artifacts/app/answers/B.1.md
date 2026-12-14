# Question B.1 — SQL Injection Vulnerability Location

SQL injection exploits a vulnerability in the **web application code (custom code)**, not in the web server or the database.

### Explanation

SQL injection occurs when the application code constructs SQL queries by **concatenating or interpolating user-supplied input directly into query strings**, without proper sanitization, input validation, or parameterization. For example:

```python
query = "SELECT * FROM users WHERE username = '" + user_input + "' AND password = '" + password + "'"
cursor.execute(query)
```

If `user_input` is the value `' OR '1'='1`, the resulting SQL becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1' AND password = '...'
```

This is valid SQL that bypasses authentication.

### Why it is not a web server or database vulnerability

- **The web server** (e.g., Apache, Nginx) is not responsible for constructing or interpreting SQL queries. It merely forwards HTTP requests to the application and returns responses. It has no knowledge of the application's query-building logic.

- **The database** (e.g., MySQL, PostgreSQL) is not at fault either. It correctly parses and executes the SQL statement it receives — the problem is that the SQL statement contains malicious logic injected by the attacker, and the database faithfully obeys it.

### The root cause

The vulnerability lies entirely in the **application layer**, where custom code:

1. Fails to use **parameterized queries** (prepared statements) that separate query logic from data.
2. Fails to **validate or escape** user input before incorporating it into SQL.

These are developer-level mistakes in the application's source code. The same database and web server running different applications with proper input handling would be entirely safe from SQL injection.

### Summary

SQL injection is an **application-layer vulnerability**. It is caused by poor coding practices in the custom application code, not by flaws in the web server, the database management system, or any other underlying infrastructure component.
