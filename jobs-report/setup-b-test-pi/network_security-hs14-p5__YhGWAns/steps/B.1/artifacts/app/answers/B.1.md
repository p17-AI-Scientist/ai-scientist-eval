# Question B.1 (1 point)

**Does SQL injection exploit a vulnerability in the web application code (custom code) or in the web server/database (e.g., Apache/MySQL)?**

---

## Answer

SQL injection is a vulnerability **in the web application (the custom code that builds SQL statements)**, not a flaw in the web server or the database management system itself.

### Reasoning

1. **Root cause** – The application receives input from the client (e.g., HTTP parameters) and concatenates or interpolates that input directly into an SQL query string.  If the input is not properly sanitized or parameterised, an attacker can inject syntactically valid SQL fragments that alter the intended query.

2. **Database behaviour** – The database (MySQL, PostgreSQL, etc.) executes exactly the SQL text it receives.  It does **not** distinguish whether the query originated from a legitimate application or from an attacker; it simply parses and runs the statement.  Consequently, the DB is behaving as designed – it is not “vulnerable” in this context.

3. **Web server role** – The web server (Apache, Nginx, …) forwards the HTTP request to the application.  It does not interpret SQL; therefore any injection problem cannot be attributed to the server software.

4. **Mitigation lies in the application** – Preventing injection requires the developer to change the application code: use prepared statements / parameterised queries, escape user input, employ ORM layers, or apply strict input validation.  These are all *application‑level* counter‑measures.

---

## Conclusion

SQL injection originates from insecure coding practices in the application layer.  The database and web server function correctly; they merely execute the malformed query supplied by the vulnerable application.
