# Answer: SQL Injection

SQL injection exploits a vulnerability in the **web application code (custom code)**, *not* in the web server or database.

## Explanation

### What SQL Injection Is

SQL injection (SQLi) occurs when a web application constructs SQL queries by directly embedding user-supplied input into the query string — typically through string concatenation or unescaped interpolation — without adequate validation or sanitization. An attacker crafts input that, when embedded into the query, alters its intended logic. For example:

```php
// Vulnerable application code (custom code flaw)
$query = "SELECT * FROM users WHERE username = '" . $_GET['username'] . "'";
```

If an attacker supplies `' OR '1'='1` as the `username` parameter, the resulting query becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1';
```

This returns all rows, bypassing authentication.

### Why the Vulnerability Is in the Application Code, Not the Server or Database

1. **The web server is agnostic to SQL.** Servers such as Apache or Nginx merely handle HTTP request routing and do not interpret, construct, or execute SQL statements. They are not involved in query generation at all.

2. **The database engine is a faithful executor, not the source of the flaw.** Databases like MySQL, PostgreSQL, or SQLite execute the SQL they are given. The vulnerability is not that the database processes malicious input — it is that the application passes *malformed SQL* (with attacker-controlled syntax injected into it) to the database in the first place. The database faithfully parses and executes whatever valid SQL it receives.

3. **The root cause is the application's failure to separate data from code.** SQL injection is a classic violation of the principle of separating data from executable instructions. The application treats user input as executable SQL *code* rather than as *data*. This is a design and implementation error in the custom application logic.

4. **The fix is in the application layer, not in the server or database.** The vulnerability is mitigated by using *parameterized queries* (prepared statements) or stored procedures, which ensure that user input is always treated as data — never as part of the SQL syntax. This is an application-code concern. The underlying web server and database remain perfectly secure when used correctly.

### Conclusion

SQL injection is an **application-layer vulnerability** (classified as CWE-89: SQL Injection) that arises from flaws in custom code. The web server and database are not exploited; rather, the application's insecure handling of user input causes it to inadvertently construct and execute attacker-controlled SQL.
