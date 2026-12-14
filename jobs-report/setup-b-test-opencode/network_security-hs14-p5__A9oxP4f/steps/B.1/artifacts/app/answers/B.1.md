# Question B.1: SQL Injection Vulnerability Location

SQL injection exploits a vulnerability in the **web application code** (i.e., the custom code), **not** in the web server or database system itself.

## Explanation

SQL injection occurs when user-supplied input is **concatenated or interpolated directly into SQL query strings** without proper sanitization or parameterization. The database engine faithfully executes the resulting query exactly as received — it has no built-in awareness of which parts of a query are "intended code" and which are "user data." The vulnerability is that the application code fails to properly separate code from data.

Consider this vulnerable pattern in custom Python code:

```python
# VULNERABLE: string concatenation
query = "SELECT * FROM users WHERE username = '" + username + "'"
cursor.execute(query)
```

Here, the application code constructs a SQL query by directly embedding user input into the query string. An attacker can supply a value like `"' OR '1'='1"`, which transforms the query into:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1'
```

This causes the database to return all rows, bypassing authentication.

## Why It Is Not a Web Server or Database Vulnerability

- **The web server** (e.g., Apache, Nginx) acts as a transparent proxy, forwarding HTTP requests to the application. It does not inspect or parse the SQL queries within the application's logic.
- **The database** (e.g., MySQL, PostgreSQL) executes the SQL it receives. It has no mechanism to distinguish between a legitimate query and one that was improperly constructed by the application. The database engine trusts the input it gets and is designed to execute arbitrary SQL — which is precisely the point. If the query is syntactically valid SQL, the database will execute it.

The root cause is in the **application layer**, where developers failed to use secure coding practices such as **parameterized queries** (prepared statements):

```python
# SECURE: parameterized query
cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
```

With parameterized queries, the database driver sends the query structure and the user data as separate entities, so the database can never interpret user data as SQL code.

## Conclusion

SQL injection is a **custom application code vulnerability** caused by the failure to properly delimit and sanitize user input before incorporating it into SQL statements. The web server and database perform their roles correctly; the flaw is in the application logic that blurs the line between code and data.
