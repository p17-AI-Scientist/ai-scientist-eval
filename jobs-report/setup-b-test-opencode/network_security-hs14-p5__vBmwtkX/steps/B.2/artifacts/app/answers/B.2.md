# Why `' OR '1' = '1` Is a Security Risk in SQL

## The Core Problem: Ambiguity Between Data and Code

The input string `' OR '1' = '1` is a security risk because it exploits SQL's **unified syntax** — in SQL, the same characters and grammar are used for both **data literals** (e.g., a string value) and **executable logic** (e.g., conditional expressions). When unsanitized user input is concatenated directly into a SQL query, this syntactic unity allows the attacker to blur the boundary between data and code.

## How the Attack Works Step by Step

Consider a typical vulnerable query construction in application code:

```python
query = "SELECT * FROM users WHERE username = '" + user_input + "'"
```

The application intends `user_input` to be a **data value** — a username string. If the user genuinely types `alice`, the final SQL becomes:

```sql
SELECT * FROM users WHERE username = 'alice'
```

which is harmless.

But if `user_input = ' OR '1' = '1`, the resulting SQL is:

```sql
SELECT * FROM users WHERE username = '' OR '1' = '1'
```

The database parses this as a **single, valid SQL statement** containing a `WHERE` clause with a condition that is always true (`'1' = '1'` is a tautology), combined with `OR` to the (always-false) `'' = 'alice'`. The logical effect is:

- `'1' = '1'` → **TRUE**
- `anything OR TRUE` → **TRUE**

Therefore **every row** in the `users` table satisfies the condition, and the attacker gains access to all user accounts — or any other unintended data.

## Why This Is a Risk, Not Just a Peculiarity

### 1. SQL interprets the attacker's string as executable logic, not data

From the database's perspective, the query is syntactically correct and semantically meaningful. The `'` in the attacker's input **closes the string literal** that the application opened, and the remainder (`OR '1' = '1`) is parsed as **new SQL keywords and expressions**. The database does not (and cannot) distinguish between what the application intended as data and what the attacker injected as code.

### 2. The attack is generic and does not require knowledge of the schema

Unlike attacks that depend on knowing table/column names, `OR '1' = '1` works on **any** query that embeds user input inside a string literal and evaluates a Boolean condition. It requires no schema knowledge and is not database-specific — it works on MySQL, PostgreSQL, SQLite, SQL Server, etc.

### 3. It enables far more than authentication bypass

While the example demonstrates login bypass, the same mechanism generalizes to:
- **UNION-based injection:** Appending `UNION SELECT ...` to extract arbitrary data.
- **Stacked queries:** Adding a semicolon and a second command such as `DROP TABLE users;` to modify or destroy data.
- **Blind injection:** Crafting conditions whose truth/noise side-effects the application's response, enabling byte-by-byte data extraction.

### 4. The root cause is the lack of a formal input–output separation

In a properly parameterized query, the application sends the query template and the data separately to the database engine. The database binds each parameter as a literal value, so even if it contains characters like `'`, `\`, or `;`, they are always treated as data. The `' OR '1' = '1` payload can only succeed because the vulnerable application **fuses data and code into one string before the database ever sees it**.

## Conclusion

The string `' OR '1' = '1` is dangerous because SQL provides no syntactic distinction between data literals and executable code at the point of query construction. An unsanitized input that contains a closing quote followed by a tautological condition effectively **rewrites the query's logic from the attacker's perspective**. The risk is a direct consequence of the application embedding raw user input into SQL text, allowing the attacker's input to be interpreted as SQL code rather than data.
