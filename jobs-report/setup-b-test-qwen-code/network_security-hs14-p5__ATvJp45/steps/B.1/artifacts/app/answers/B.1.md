# Answer to Question B.1: SQL Injection — Where Does the Vulnerability Reside?

SQL injection exploits a vulnerability in the **web application code (custom code)**, not in the web server or database software.

---

## Explanation

SQL injection occurs when an application **concatenates user-supplied input directly into a SQL query string** without proper separation between code and data. For example:

```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
cursor.execute(query)
```

The vulnerability is the application developer's failure to use **parameterized queries** (prepared statements) or to properly escape user input:

```python
# Correct — input is treated as data, never as code
cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
```

### Why it is not a web server vulnerability

The web server (e.g., Apache, Nginx) simply receives the HTTP request, parses the headers and body, and forwards them to the application. It does not interpret the content of the request as SQL. If the web server were vulnerable, *every* application behind it would be affected regardless of code quality — but in practice, one application on a shared server may be vulnerable to SQL injection while a neighboring application on the same server is perfectly secure.

### Why it is not a database vulnerability

The database engine (e.g., MySQL, PostgreSQL) executes the SQL it receives **correctly**. When the injected payload `' OR '1'='1' --` is sent, the database sees a syntactically valid SQL statement and executes it as intended. The database is doing exactly what it was told to do. The problem is that the application sent malicious SQL under the illusion that it was a legitimate query built from trusted logic.

### The core distinction: code/data confusion

The fundamental principle is **separation of code and data**. In a parameterized query, the database first parses the SQL *template* (the code) and then binds the user input as *data* — the data cannot alter the structure of the query. SQL injection bypasses this separation by convincing the application to incorporate the attacker's input into the SQL *code* itself.

This is a classic **input validation and output encoding** failure in the application layer, classified as **CWE-89 (SQL Injection)** in the OWASP Top 10.

---

## Conclusion

SQL injection is an application-layer vulnerability rooted in the **custom code's failure to properly separate SQL code from user-provided data**. Neither the web server nor the database engine is at fault; they both perform their roles correctly. The fix is also application-side: use parameterized queries, input validation, and the principle of least privilege for database accounts.
