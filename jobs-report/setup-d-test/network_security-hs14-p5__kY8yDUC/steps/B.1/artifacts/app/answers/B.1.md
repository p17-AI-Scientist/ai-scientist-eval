# Question B.1 – SQL Injection

**Answer:**

SQL injection is a vulnerability that resides in the **web application code**, not in the web server or the database management system itself.

### Reasoning

1. **Origin of the flaw** – The injection occurs because the application builds SQL statements by concatenating untrusted input (e.g., data from a form, URL parameter, or cookie) directly into a query string. This is a programming error in the application layer.

2. **Database behaviour** – The database engine (MySQL, PostgreSQL, etc.) merely executes the SQL it receives. It does not differentiate whether the query was built safely or not; it will run any syntactically valid SQL, including malicious payloads supplied by the attacker.

3. **Web‑server role** – The web server (Apache, Nginx, etc.) forwards the HTTP request to the application. It has no knowledge of the SQL that will be generated downstream, so it cannot be the source of the injection.

4. **Mitigation location** – Defenses such as prepared statements, parameterised queries, input validation, and ORM frameworks are applied in the application code. Hardening the web server or the database alone does not eliminate the vulnerability.

5. **Common misconception** – Some database configurations (e.g., permissive user privileges) can aggravate the impact of an injection, but they do not *cause* the injection. The root cause remains the insecure handling of user input in the application.

### Conclusion

SQL injection exploits a **vulnerability in the custom web‑application code** that constructs SQL queries. The web server and the database are merely victims that execute the malicious query; they are not the source of the flaw.
