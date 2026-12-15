# B.2 — SQL Injection via `' OR '1' = '1`

## Explanation

The string `' OR '1' = '1` is a **SQL injection** payload. It is a security risk because, when user-supplied input is concatenated directly into an SQL query string without sanitisation or parameterisation, the injected fragment can **alter the logical structure of the query**, causing unintended behaviour.

## Concrete mechanism

Consider a typical authentication query that an application might build by string concatenation:

```sql
SELECT * FROM users
WHERE username = '<input_username>' AND password = '<input_password>';
```

If an attacker supplies the input `' OR '1' = '1` for *either* the username or password field, the resulting query becomes:

```sql
SELECT * FROM users
WHERE username = '' OR '1' = '1' AND password = '<password>';
-- or equivalently (depending on field):
WHERE username = '<username>' AND password = '' OR '1' = '1';
```

The expression `'1' = '1'` is a **tautology** — it always evaluates to `TRUE`. Due to SQL's logical operator precedence (`AND` binds tighter than `OR`), the `OR` effectively **short-circuits** the entire `WHERE` clause to `TRUE`, returning **all rows** from the `users` table (or, in the case of an authentication check, granting access to the first user). This allows the attacker to **bypass authentication** entirely.

## Why this is dangerous

1. **Authentication bypass**: As shown above, the attacker can log in as any user (often the first/administrative account) without knowing valid credentials.
2. **Data exfiltration**: Beyond authentication, similar injection techniques can be used with `UNION SELECT` or error-based methods to read, modify, or delete arbitrary data from the database.
3. **Escalation**: Depending on database permissions, an attacker may execute administrative commands, access the operating system, or pivot to other systems.

## Root cause and mitigation

The root cause is **improper handling of user input** — specifically, building SQL queries by string concatenation or interpolation. The standard mitigations are:

- **Parameterised queries (prepared statements)**: The database treats input values as data, not as part of the query syntax, making injection impossible.
- **Input validation and sanitisation**: Rejecting or escaping special characters such as single quotes, though this is a secondary defence and is brittle compared to parameterisation.
