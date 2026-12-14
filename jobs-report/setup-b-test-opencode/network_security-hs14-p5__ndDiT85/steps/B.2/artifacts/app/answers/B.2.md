# Answer B.2 – Why `' OR '1' = '1` is dangerous

**Core idea**: The string `"' OR '1' = '1"` (or any logical tautology) can turn a *data* value into *executable SQL code* when the application interpolates user input directly into an SQL statement. Because the expression is always true, it subverts the intended query logic and often leads to unauthorized data exposure or modification.

---

## How the string is used in a vulnerable query
Consider a typical (insecure) Python snippet:
```python
username = request.GET["user"]
query = "SELECT * FROM accounts WHERE username = '" + username + "'"
cursor.execute(query)
```
If `username` is the literal string `"' OR '1' = '1"`, the resulting query becomes:
```sql
SELECT * FROM accounts WHERE username = '' OR '1' = '1'
```

- The original intention was to compare `username` to a single literal value.
- Because the single quote ends the literal, the remainder `OR '1' = '1'` is parsed as **SQL syntax**.
- `'1' = '1'` is a **tautology** – it evaluates to true for every row.
- Consequently the `WHERE` clause simplifies to `TRUE`, causing the query to return **all rows** from `accounts` instead of just the one belonging to the supplied username.

---

## Security consequences
1. **Unauthorized data disclosure**
   - An attacker can retrieve the entire contents of a table (e.g., all user passwords, personal data) by exploiting the always‑true predicate.
2. **Authentication bypass**
   - In a login check such as
   ```sql
   SELECT * FROM users WHERE email = '$email' AND password = '$pw'
   ```
   supplying `email = "' OR '1'='1"` and any password yields:
   ```sql
   SELECT * FROM users WHERE email = '' OR '1'='1' AND password = '...'
   ```
   The condition becomes true regardless of the password, allowing the attacker to log in as the first user in the table.
3. **Data manipulation**
   - Similar constructs can be used in `UPDATE` or `DELETE` statements to affect **all rows** (`UPDATE accounts SET balance = 0 WHERE '1'='1'`).
4. **Chaining further attacks**
   - Once the attacker can run arbitrary SELECT statements, they can discover schema information, enumerate tables, and craft additional payloads (e.g., UNION‑based attacks, file reads, command execution).

---

## Why the check is needed
- **Separation of code and data**: Proper handling (prepared statements, parameterised queries, ORM APIs) ensures the user‑supplied value is treated *only* as data, never as part of the SQL grammar.
- **Escaping is insufficient**: Even if quotes are escaped, an attacker can still inject logical operators or comment delimiters (`--`). The only safe approach is to avoid string concatenation altogether.
- **Principle of least privilege**: The database should run with minimal rights; however, if the query logic is subverted, the attacker can leverage those rights to read or modify data they should not access.

---

## Conclusion
The input string `"' OR '1' = '1"` is a security risk because, when injected into an unsanitised SQL statement, it terminates the intended string literal and introduces an always‑true logical expression. This transforms a selective query into one that matches *all* rows, enabling data leakage, authentication bypass, and other malicious actions. Proper input handling—parameterised queries or rigorous validation—prevents the interpreter from treating user input as executable SQL.

---

*Score: 1 point*