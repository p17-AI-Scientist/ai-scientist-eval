# Question B.2 — Why `' OR '1' = '1` Is a Security Risk

Input strings such as `' OR '1' = '1` are a security risk because, when embedded directly into an SQL query without sanitization, they **alter the query's logical structure** so that it always evaluates to `TRUE` — bypassing authentication or retrieving unintended data.

### Mechanism

Consider a typical (vulnerable) authentication query constructed by concatenating user input:

```sql
SELECT * FROM users WHERE username = 'alice' AND password = '<user_input>'
```

If the attacker supplies the string `' OR '1' = '1` as the password, the resulting SQL becomes:

```sql
SELECT * FROM users WHERE username = 'alice' AND password = '' OR '1' = '1'
```

### Why this bypasses authentication

The injected `'` **closes the password string literal**, and the appended `OR '1' = '1'` is a **constant-true condition** that makes the entire `WHERE` clause evaluate to true regardless of the actual username or password. The query effectively becomes:

```sql
SELECT * FROM users WHERE username = 'alice' AND password = '' OR TRUE
```

Since `OR TRUE` always yields `TRUE`, the `WHERE` clause is satisfied for every row in the table. The attacker gains access — often as the first user in the result set, which is frequently an administrative account.

### Why the database "executes" this successfully

From the database's perspective, this is **valid SQL syntax**. The database does not know or care that `OR '1' = '1'` is malicious; it simply evaluates the Boolean expression as instructed. This is the essence of SQL injection: the attacker injects **SQL code** (not data) into a context where the parser expects **data values**, and the database executes the injected code.

### Potential consequences beyond authentication bypass

This technique can be extended for:

- **Data exfiltration:** Using `UNION SELECT` to retrieve arbitrary data from other tables.
- **Data modification:** Injecting `; DROP TABLE users;--` to append destructive statements.
- **Privilege escalation:** Manipulating queries to extract hash values or alter records.

### The fundamental problem

The string is a security risk because the application **fails to distinguish between data and code**. When user input is concatenated directly into a query string, the SQL parser cannot tell whether a single quote (`'`) is part of the intended data or the attacker's attempt to break out of the string literal and inject new SQL commands.

### The proper fix

Use **parameterized queries** (prepared statements) that separate SQL logic from data:

```python
cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
```

With parameterized queries, the database treats the input strictly as **data** — never as executable code — regardless of its content.
