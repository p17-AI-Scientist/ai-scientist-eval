# Question B.2: Why `' OR '1' = '1` Is a Security Risk

Input strings such as `' OR '1' = '1` (often called a **SQL injection payload**) are a security risk because they exploit the fact that, when user input is embedded directly into a SQL query without proper delimitation, the input is interpreted as **SQL code** rather than as **data**.

## Mechanism of the Attack

Consider the following typical (vulnerable) application code:

```python
query = "SELECT * FROM users WHERE username = '" + userInput + "' AND password = '" + password + "'"
cursor.execute(query)
```

The application intends `userInput` to be a simple username value. When the user enters a legitimate name such as `alice`, the resulting SQL is:

```sql
SELECT * FROM users WHERE username = 'alice' AND password = '...'
```

This is a normal query that returns the row for `alice` only if the password matches.

Now suppose Eve enters the payload `' OR '1' = '1` as the username. The resulting query becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '...'
```

The payload has **broken out of the string literal** and injected a new SQL expression:

- `'` closes the opening string literal.
- `OR '1' = '1'` is a boolean expression that is **always true**.
- `AND password = '...'` is then attached, but due to the `OR`, the overall WHERE clause is satisfied regardless of the password value.

The query now returns all user rows, effectively bypassing authentication.

## Why This Is a Security Risk

The core issue is **ambiguous syntax**. The payload `' OR '1' = '1` is both:

1. **A valid SQL expression**: It is syntactically correct SQL that the database parser can process.
2. **A value that breaks the intended query structure**: It closes the original string literal and introduces new logic (`OR '1' = '1'`) that the developer never intended.

This ambiguity only arises because the application conflates the query's code (the SQL structure) with user data (the input value). The database cannot tell the difference — it executes the full query as parsed, and the injected `OR` clause changes the query's semantics entirely.

## General Principle

This is not just about the specific payload `' OR '1' = '1`. The same principle applies to any input that contains **SQL metacharacters** (such as `'`, `;`, `--`, `/*`, `*/`) that can:

- **Break out of a string literal** (e.g., the single quote `'`).
- **Terminate the query** (e.g., the semicolon `;`).
- **Comment out the rest of the query** (e.g., `--` to ignore a password check).
- **Introduce new SQL statements** (e.g., `'; DROP TABLE users; --` to execute arbitrary commands).

## Prevention

The only reliable way to prevent this risk is to use **parameterized queries** (prepared statements) at the application level:

```python
cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (userInput, password))
```

In this model, the database driver sends the SQL structure and the user data as separate parameters. The database treats user data strictly as values — never as executable code — eliminating the ambiguity entirely.

Alternatively, input validation (whitelisting allowed characters) or stored procedures with parameter binding can help, but parameterized queries are the industry-standard, defense-in-depth solution.

## Summary

`' OR '1' = '1` is a security risk because it is **syntactically valid SQL** that, when embedded in a query, **changes the query's logical meaning** — turning a selective lookup into a tautology that returns all rows. This is possible only because the application fails to properly separate SQL code from user data, allowing the user's input to be interpreted as executable SQL commands rather than as literal values.
