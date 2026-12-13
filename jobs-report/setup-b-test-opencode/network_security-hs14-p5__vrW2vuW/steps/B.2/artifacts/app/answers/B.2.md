# Answer B.2 – Why the literal `' OR '1' = '1` is a security risk (1 point)

## 1. What the string looks like to the SQL engine
When a user‑controlled value is interpolated directly into an SQL statement, the resulting query is parsed as a single SQL command.  The fragment
```
' OR '1' = '1
```
contains:
- a closing quote (`'`) that terminates the preceding literal, 
- the Boolean operator `OR`,
- another literal `'1'`, the equality operator `=`, and a second literal `'1'`.
When the parser reads this, the original predicate is effectively replaced by a tautology (`'1' = '1'`), which is always true.

## 2. Typical context – authentication query
Consider a naïve login query that concatenates the supplied *username* and *password*:
```sql
SELECT * FROM users
WHERE username = '{username}' AND password = '{password}';
```
If an attacker supplies the password field as `"' OR '1' = '1"`, the query becomes:
```sql
SELECT * FROM users
WHERE username = 'alice' AND password = '' OR '1' = '1';
```
Because `AND` has higher precedence than `OR`, the condition simplifies to:
```
(username = 'alice' AND password = '') OR ('1' = '1')
```
The right‑hand side `'1' = '1'` is true for **every** row, so the `WHERE` clause matches the entire `users` table.  The database returns at least one row, and the application interprets this as a successful login.

## 3. General consequences
- **Bypass of any predicate** – Any statement that relies on a predicate (e.g., `WHERE id = ?`, `WHERE status = 'active'`) can be turned into a tautology, granting the attacker access to data they should not see.
- **Escalation** – Once inside, the attacker can chain additional injection payloads (e.g., `UNION SELECT …`, `DROP TABLE …`) because the query is now under their control.
- **Data disclosure / modification** – The attacker may retrieve confidential rows, modify data, or execute administrative commands.

## 4. Why proper checking prevents the risk
- **Escaping / quoting** – If the `'` inside the input is escaped (e.g., `''` for SQL Server) or the whole value is sent as a bound parameter, the literal is treated *as data*, not as part of the SQL syntax. The database then searches for the exact string `' OR '1' = '1`, which does not match any legitimate password.
- **Prepared statements** – The driver separates the query structure from the supplied values, guaranteeing that user input cannot terminate a literal or inject operators.
- **Input validation** – Rejecting characters such as single quotes or enforcing a strict format (e.g., only alphanumeric passwords) reduces the attack surface, though it is secondary to proper parameterisation.

## 5. Summary
The string `' OR '1' = '1` is dangerous because, when inserted unescaped into an SQL statement, it **closes a quoted literal and injects the Boolean expression `OR '1' = '1`**, which is always true.  This transforms a restrictive `WHERE` clause into a tautology, allowing the attacker to bypass authentication, retrieve or manipulate data, and possibly execute arbitrary SQL commands.  Proper escaping, prepared statements, or strict validation are required to keep the input from being interpreted as SQL syntax.
