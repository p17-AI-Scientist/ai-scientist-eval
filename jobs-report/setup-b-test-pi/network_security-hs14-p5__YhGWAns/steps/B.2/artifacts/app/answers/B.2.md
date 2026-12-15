# Question B.2 (1 point)

**Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?**

---

## Answer

The string `"' OR '1' = '1"` contains SQL syntax that, when inserted unchanged into a query, changes the logical meaning of the statement.  If the application builds a query by simple string concatenation, this payload can turn a conditional expression that should evaluate **only for a specific user** into an expression that is **always true**, thereby granting the attacker unauthorized access or allowing arbitrary data manipulation.

### Detailed reasoning

1. **Typical vulnerable query**
   ```sql
   SELECT * FROM users WHERE username = '<USER_INPUT>' AND password = '<PASS_INPUT>';
   ```
   If the attacker supplies the username `alice.muster@gmail.com` and the password payload `"' OR '1' = '1"` (assuming the password field is the only one unsanitised), the resulting SQL becomes:
   ```sql
   SELECT * FROM users WHERE username = 'alice.muster@gmail.com' AND password = '' OR '1' = '1';
   ```
   Notice that the closing quote after `password = '` ends the string literal, then the injected `OR '1'='1` is interpreted as a logical **OR** clause.

2. **Logical effect**
   * The clause `password = ''` is evaluated (normally false for any real password).
   * The `OR '1' = '1'` clause is a constant expression that is **always true**.
   * Because `A AND (B OR true)` simplifies to `A AND true`, the overall `WHERE` predicate reduces to `username = 'alice.muster@gmail.com'` – the password check is bypassed.
   * If the attacker also injects into the username field, they can remove the username predicate entirely, yielding a query that returns **all rows**.

3. **Consequences**
   * **Authentication bypass** – The attacker can log in without knowing a valid password.
   * **Data leakage / manipulation** – By appending additional statements (e.g., `; DROP TABLE users;`), the attacker may delete or alter data.
   * **Privilege escalation** – Access to privileged accounts may be achieved if the same technique is applied to admin‑only queries.

4. **Why proper checking helps**
   * **Escaping** – Converting special characters (e.g., `'` → `\'`) ensures they are treated as literal data, not as query delimiters.
   * **Parameterized queries / prepared statements** – The database receives the user‑supplied value as a separate parameter, never concatenated into the SQL text, so the payload cannot alter the query’s syntax.
   * **Whitelist validation** – Restricting input to allowed characters or patterns eliminates the possibility of including SQL keywords such as `OR`.

---

## Conclusion

An input string like `' OR '1' = '1` is dangerous because, when inserted directly into an SQL statement, it injects additional logical operators that make a condition universally true.  Without sanitisation or parameterisation, the database executes the altered logic, allowing attackers to bypass authentication and perform unauthorized operations.
