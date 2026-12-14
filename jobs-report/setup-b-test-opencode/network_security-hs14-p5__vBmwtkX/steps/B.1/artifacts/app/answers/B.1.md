# SQL Injection: Vulnerability Location

## Answer

SQL injection exploits a vulnerability in the **web application code** (custom code), **not** in the web server or database software.

## Reasoning

### The nature of SQL injection

SQL injection occurs when an application **fails to properly separate code from data** when constructing SQL queries. The most common manifestation is string concatenation (or equivalent string formatting) of unsanitized user input directly into a query string, as illustrated below:

```python
# Vulnerable application code:
query = "SELECT * FROM users WHERE username = '" + user_input + "'"
cursor.execute(query)
```

If `user_input` contains a crafted payload such as `' OR '1'='1`, the resulting SQL statement becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1'
```

which evaluates to `true` for every row, bypassing authentication.

### Why it is an application-layer vulnerability

1. **The web server** (e.g., Apache, Nginx) and the **database engine** (e.g., MySQL, PostgreSQL) are functioning as designed. They parse and execute valid SQL syntax they receive; neither is confused by the injected content. The SQL statement that reaches the database is syntactically and semantically valid SQL — it is just not the statement the application intended to send.

2. **The failure is in the application's responsibility to distinguish data from code.** The application, not the server or database, is supposed to:
   - Validate and sanitize user input, or
   - Use parameterized queries / prepared statements, which treat user-supplied values strictly as **data**, never as executable SQL.

3. **The same database and web server are immune** when the application uses proper coding practices. For example, replacing the vulnerable pattern above with:
   ```python
   cursor.execute("SELECT * FROM users WHERE username = %s", (user_input,))
   ```
   eliminates the injection vulnerability entirely, while running on the exact same web server and database version. This demonstrates conclusively that the vulnerability resides in the application code, not the underlying infrastructure.

### When could it appear to be a server/database vulnerability?

There are edge cases where underlying infrastructure bugs (e.g., a database engine flaw allowing stack-based buffer overflows or escape-sequence bypasses in certain drivers) can contribute to or enable injection-like attacks. However, these are extremely rare, typically classified as separate software vulnerabilities (e.g., CVEs in MySQL or PHP), and are not what is meant by "SQL injection." The canonical SQL injection attack path does not require any bug in the web server or database — it requires only insecure application code.

## Conclusion

SQL injection is an **application-layer vulnerability** caused by custom code that constructs SQL queries by directly embedding unsanitized user input. The web server and database act correctly according to their specifications; the vulnerability lies entirely in the application's failure to properly parameterize queries and separate data from code.
