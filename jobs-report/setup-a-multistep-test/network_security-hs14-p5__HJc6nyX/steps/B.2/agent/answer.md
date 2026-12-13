**Answer – B.2 (1 pt)**  

---  

### 1. What the string looks like in a query  

Assume the application builds a query by naïvely concatenating a user‑supplied value `v` into a `WHERE` clause, e.g.

```sql
SELECT * FROM users WHERE username = '<v>';
```

If `v` is the literal string  

```
' OR '1' = '1
```

the resulting SQL sent to the DBMS becomes  

```sql
SELECT * FROM users WHERE username = '' OR '1' = '1';
```

### 2. How the SQL grammar interprets it  

* The first `'` closes the original string literal (`username = ''`).  
* The token `OR` is now interpreted as a **logical operator** joining two Boolean expressions.  
* `'1' = '1'` is a **tautology** that always evaluates to **TRUE**.  

Thus the `WHERE` predicate simplifies to  

\[
\underbrace{(\text{username}= '')}_{\text{normally FALSE}} \;\; \mathbf{OR} \;\; \underbrace{(\text{'1'} = \text{'1'})}_{\text{TRUE}} \;\; \equiv \;\; \textbf{TRUE}.
\]

Because the predicate is always true, the DBMS returns **all rows** of the `users` table instead of only the row that matches the intended username.

### 3. Security consequences  

| Consequence | Explanation |
|-------------|-------------|
| **Authentication bypass** | When the query is part of a login check (`SELECT * FROM users WHERE username = ? AND password = ?`), injecting `OR '1'='1` makes the `WHERE` clause always true, allowing the attacker to log in as the first user (often an admin). |
| **Data disclosure** | Queries intended to filter a subset of rows now return the whole table, leaking sensitive information (password hashes, personal data, etc.). |
| **Data manipulation** | Similar payloads can be appended to `UPDATE` or `DELETE` statements, causing mass updates or deletions (`UPDATE accounts SET balance=0 WHERE username='admin' OR '1'='1'`). |
| **Privilege escalation** | By forcing the DBMS to execute additional statements (using `;` or comment markers), an attacker may run arbitrary SQL (`' ; DROP TABLE users; --`). |

### 4. Why “not properly checked” matters  

* **Lack of validation** – The application does not verify that the input conforms to the expected syntax (e.g., alphanumeric username).  
* **Absence of sanitisation** – Special characters such as the single quote (`'`) are not escaped, so they break out of the intended literal.  
* **No use of safe APIs** – Direct string concatenation bypasses prepared statements or parameterised queries that would send the value to the DBMS as data, not as part of the SQL grammar.  

Hence, an input string containing SQL control characters (`'`, `"` , `--`, `;`, `OR`, `AND`, etc.) can **alter the structure of the query** and execute unintended logic, which is why such inputs are a security risk when not properly checked.
