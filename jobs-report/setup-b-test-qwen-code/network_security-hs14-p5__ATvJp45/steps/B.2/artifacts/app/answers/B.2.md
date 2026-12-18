# Answer to Question B.2: Why `' OR '1' = '1` Is a Security Risk

The input string `' OR '1' = '1` is a security risk because it **breaks out of the intended SQL string literal** and injects an always-true condition that causes the database to return every row in the queried table — effectively bypassing authentication or filtering logic entirely.

---

## How the Payload Works

Consider a typical vulnerable authentication query:

```sql
SELECT * FROM users
WHERE username = 'alice' AND password = '' OR '1' = '1';
```

The payload `' OR '1' = '1` works by inserting itself into the query string as follows. If the application concatenates the raw password input into the SQL string:

```
"SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
```

Then a user who enters `' OR '1' = '1` as their **password** (or username) produces:

```sql
SELECT * FROM users WHERE username = 'alice' AND password = '' OR '1' = '1'
```

The single quote at the beginning **closes** the password string literal that the application opened. The remaining text ` OR '1' = '1` is then parsed by the SQL engine as **code**, not data:

| Part | Role |
|---|---|
| `SELECT * FROM users WHERE username = 'alice' AND password = '` | Legitimate query up to the closing quote of the password field |
| `'` | The closing quote of the password string — the payload starts here |
| `OR` | SQL boolean operator |
| `'1' = '1'` | A comparison that is **always true** |
| `'` | The application's trailing quote — now unmatched or ignored by the SQL parser |

The resulting condition `WHERE ... AND password = '' OR '1' = '1'` is equivalent to:

```
WHERE (password = '') OR (true)
```

Since `'1' = '1'` is perpetually true, the entire `WHERE` clause evaluates to true for **every row** in the `users` table. The query returns all users (or, if `LIMIT 1` is not used, the first row depending on the application's logic — often the first user in the database, which may be an administrator).

---

## Why This Is Dangerous

**1. Authentication bypass.** The most common impact: the attacker logs in as any user — typically the first user in the database, which is often `admin` — without knowing any valid password. The application grants access because the query returns a row.

**2. Information disclosure.** If used on queries other than authentication (e.g., a search or data retrieval function), the payload causes the query to return the entire contents of a table, exposing sensitive data such as credentials, personal information, or business secrets.

**3. Chained attacks.** The payload can be extended with SQL keywords such as `UNION`, `;`, and `DROP` to extract data from other tables or destroy the database:

```
' OR '1' = '1'; DROP TABLE users; --
```

This would not only authenticate the attacker but also delete the entire users table.

---

## The Underlying Mechanism: Lack of Separation Between Code and Data

The danger stems from the same root cause as SQL injection in general: the application treats **user-supplied text as part of the SQL command** rather than as a parameter. The SQL parser cannot distinguish between the programmer's intended query structure and the attacker's injected structure, so it executes the combined string as one coherent (but maliciously altered) statement.

Proper use of **parameterized queries** eliminates this risk because the database first compiles the SQL template with placeholders (e.g., `?` or `%s`) and then binds the input as data — the database never re-parses the input as SQL code. In a parameterized query, `' OR '1' = '1` would be treated as a literal string value for the password field, which would simply fail to match any row, and the attack would be harmless.

---

## Conclusion

The string `' OR '1' = '1` is dangerous because it **closes the intended string literal and appends a tautology** to the SQL `WHERE` clause, turning a selective query into one that matches all rows. This bypasses authentication, leaks data, and can be extended into destructive attacks. The vulnerability exists only when the application fails to separate SQL code from user-supplied data through parameterized queries or equivalent mechanisms.
