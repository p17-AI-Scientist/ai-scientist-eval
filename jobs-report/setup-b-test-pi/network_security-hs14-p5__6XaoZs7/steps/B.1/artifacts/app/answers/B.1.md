# Question B.1: Does SQL Injection Exploit Application Code or Web Server/Database?

## Answer

SQL injection exploits a vulnerability in the **web application code** (custom code), **not** in the web server or the database itself.

## Explanation

SQL injection occurs when a web application **concatenates unsanitized user input directly into a SQL query string**, causing the injected input to be interpreted as part of the SQL command rather than as data. The vulnerability lies in how the **application constructs the query**, not in any flaw in the database engine or the web server.

### Why it is an application-layer issue

Consider the following (insecure) application code:

```python
query = "SELECT * FROM users WHERE username = '" + user_input + "'"
cursor.execute(query)
```

If `user_input` is `' OR '1'='1' --`, the resulting query becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1' --'
```

This is syntactically valid SQL, and the database **executes it exactly as written**. The database and the web server are behaving correctly — the database is executing a well-formed SQL statement. The problem is that the **application** failed to distinguish between data and code, allowing user-controlled input to alter the SQL structure.

### Counterfactual: If the database/web server were vulnerable

If the vulnerability were in the web server (e.g., Apache) or the database (e.g., MySQL), we would expect:

- Malformed SQL to be rejected or misinterpreted by the database engine.
- The web server to mangle or inject unintended commands.

But with a parameterized query, the same input is safe:

```python
cursor.execute("SELECT * FROM users WHERE username = %s", (user_input,))
```

The database receives the query structure and the data **separately**, and interprets `user_input` strictly as a string value. The same input produces no injection. This demonstrates that the issue was never with the database — the database is perfectly capable of distinguishing data from code when given a properly structured request.

## Conclusion

SQL injection is an **application-layer vulnerability** caused by insecure coding practices that fail to separate SQL logic from user-supplied data. Fixing it requires changes to the application's code (e.g., parameterized/prepared statements), not a patch to the web server or database.
