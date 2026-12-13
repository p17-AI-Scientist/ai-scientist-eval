# Answer B.1 – Origin of the SQL‑Injection Vulnerability (1 point)

SQL injection is **a flaw in the application’s own code**, not a problem in the web server or the database engine itself.

### Why the vulnerability resides in the application
1. **Construction of the query** – The attack succeeds only when the application builds an SQL statement by concatenating or interpolating untrusted input (e.g., request parameters) directly into the query string.
2. **Lack of proper encoding / parameterisation** – The developer fails to use prepared statements, bound parameters, or proper escaping. This logical error is introduced in the application’s source code.
3. **The database’s role** – The database (MySQL, PostgreSQL, …) merely executes whatever SQL it receives. It does **not** decide whether the query is safe; it only reports syntax errors if the statement is malformed. The database’s behavior is deterministic and does not contain a bug that allows arbitrary injection.
4. **The web server’s role** – The web server (Apache, Nginx, …) forwards the HTTP request to the application. It does not parse or interpret SQL, so it cannot be the source of an injection flaw.

### Summary
- The **vulnerable code** is the part of the web application that incorporates user‑supplied data into an SQL string without adequate sanitisation.
- The **web server and database** are merely the platforms that host and execute the code; they are not the locus of the defect.

Thus, SQL injection exploits a vulnerability in the **custom application code**.
