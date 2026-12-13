# Answer to Question B.1: SQL Injection — Where Does the Vulnerability Reside?

## Answer

SQL injection exploits a vulnerability in the **web application code** (the custom application logic), **not** in the web server or database software.

---

## Explanation

### The Core Distinction: Data vs. Code

SQL injection occurs when an attacker supplies **untrusted input** that is concatenated directly into a SQL query string, thereby turning **data** (user input) into **executable code** (SQL commands). The fundamental problem is that the application fails to distinguish between the two — it sends raw, unsanitised input into a SQL query builder or template.

For example, consider this vulnerable application code:

```python
query = "SELECT * FROM users WHERE username = '" + username + "'"
cursor.execute(query)
```

If `username` is set to `' OR '1'='1`, the resulting query becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1'
```

The attacker has **injected** additional SQL logic (`OR '1'='1'`) by crafting input that the application treats as part of the SQL command rather than as data.

### Why It Is Not a Web Server or Database Vulnerability

1. **The web server (e.g., Apache, Nginx) is unaffected.** The web server's job is to receive HTTP requests and forward them to the application. It does not parse, interpret, or execute SQL. The request containing the malicious input is passed through the web server unmodified. The vulnerability exists in how the application *processes* that request.

2. **The database (e.g., MySQL, PostgreSQL) is not vulnerable by design.** Databases are intended to execute SQL commands — that is precisely their function. The SQL parser correctly interprets the injected payload as SQL syntax. There is no bug or misconfiguration in the database software; the database is faithfully executing what it was told. The problem is that the **application sent it a malicious query** in the first place.

3. **Any properly written application on the same web server and database would be unaffected.** If every application correctly parameterises its queries, no amount of SQL injection payloads in HTTP requests would cause harm. The fault lies exclusively with the specific application that fails to separate code from data.

### The Correct Fix Resides in Application Code

The standard mitigation is **parameterised queries** (also called prepared statements), which is an application-code-level solution:

```python
query = "SELECT * FROM users WHERE username = %s"
cursor.execute(query, (username,))
```

Here, the database driver ensures that the `username` parameter is always treated as **data**, never as executable SQL, regardless of its contents. This separation is enforced at the application-to-database protocol level, but the responsibility for using it lies with the application developer.

---

## Conclusion

SQL injection is a vulnerability in the **custom web application code** because it results from the application's failure to properly separate user-supplied data from SQL command text. Neither the web server nor the database is at fault — the web server correctly forwards the request, and the database correctly executes the query it receives. The flaw is solely in how the application constructs that query from untrusted input.
