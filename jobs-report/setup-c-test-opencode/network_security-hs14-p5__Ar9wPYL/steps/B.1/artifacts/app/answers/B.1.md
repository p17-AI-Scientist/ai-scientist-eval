# Answer B.1: SQL Injection (1 point)

SQL injection is **primarily a vulnerability in the web‑application’s custom code**.

- The attacker’s payload is supplied through input that the application forwards to the database.
- If the application concatenates, interpolates, or otherwise incorporates user‑controlled data into an SQL statement without proper escaping, parameterisation, or validation, the resulting query can be altered – this is the injection point.
- The web server (e.g., Apache) and the database engine (e.g., MySQL) behave exactly as specified: the database will execute any syntactically valid SQL it receives, and the web server will forward the request to the application. They do **not** autonomously detect or block malicious payloads.

Therefore, the root cause lies in the **application layer** where the developer fails to handle input safely, not in the underlying server or database software. Proper mitigation (prepared statements, ORM, input validation) must be introduced in the application code.
