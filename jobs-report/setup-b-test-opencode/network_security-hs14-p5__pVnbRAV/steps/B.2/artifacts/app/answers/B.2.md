# Answer B.2 – Why the string `' OR '1' = '1` is dangerous (1 point)

## Logical impact on an SQL statement
When a web‑application interpolates a user‑supplied value directly into a query, the final SQL text is built by simple string concatenation, e.g.:
```sql
SELECT * FROM users WHERE username = '{user}' AND password = '{pwd}';
```
If an attacker supplies the value `"' OR '1' = '1"` for **either** `user` or `pwd`, the query becomes:
```sql
SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '{pwd}';
```
Because the predicate `'1' = '1'` is a **tautology** (always true), the `WHERE` clause collapses to:
```sql
WHERE (TRUE)  -- the rest of the clause is effectively ignored
```
Thus **all rows** of the `users` table satisfy the condition, and the database returns a record (often the first one) regardless of the real credentials.

## Security consequences
1. **Authentication bypass** – The attacker can log in without knowing a legitimate username/password pair.
2. **Data exposure** – If the same technique is used in other queries (e.g., `SELECT credit_card FROM payments WHERE id = '{input}'`), the attacker can retrieve arbitrary rows.
3. **Further exploitation** – Once inside, the attacker may chain additional injections to update or delete data, or even execute stacked queries if the DB permits them.

## Root cause
The string contains **SQL control characters** (`'`, `OR`, `=`) that terminate the intended literal value and introduce new logical operators.  Without proper **input validation** (whitelisting) or, preferably, **parameterised queries** (prepared statements), the database interprets those characters as part of the query language rather than as data.  Consequently the attacker “injects” additional SQL code, hijacking the control flow of the statement.

---

**In summary**, `' OR '1' = '1` is a security risk because it transforms a benign equality check into a universally true condition, allowing the attacker to subvert the intended logic of the query and gain unauthorized access or data.