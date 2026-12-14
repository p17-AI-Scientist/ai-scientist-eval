# Answer B.2: Why the string `' OR '1' = '1` is a security risk (1 point)

The literal string
```
' OR '1' = '1
```
contains **SQL syntax** that can change the logical meaning of a query when it is inserted directly into an SQL statement without proper sanitisation.

### Mechanism of the attack
1. **Typical vulnerable query**
   ```sql
   SELECT * FROM users WHERE username = '$USERNAME' AND password = '$PASSWORD';
   ```
   The application substitutes the user‑supplied `$USERNAME` and `$PASSWORD` values by simple string concatenation.
2. **Attacker supplies the payload**
   - Suppose the attacker provides the username as `admin` and the password as `' OR '1' = '1`.
   - After substitution the query becomes:
   ```sql
   SELECT * FROM users WHERE username = 'admin' AND password = '' OR '1' = '1';
   ```
3. **SQL logical evaluation**
   - The `WHERE` clause is parsed as:
     ```
     (username = 'admin' AND password = '') OR ('1' = '1')
     ```
   - The expression `'1' = '1'` is always true, so the entire `WHERE` clause evaluates to true for every row.
   - Consequently the database returns **all user records**, effectively bypassing authentication.

### Why it is a risk
- **Arbitrary code injection**: The attacker can inject any valid SQL fragment (e.g., `UNION SELECT …`, `DROP TABLE …`). The example shows the simplest case – a tautology that always evaluates to true.
- **Loss of confidentiality/integrity**: By forcing the query to return data not intended for the attacker, or by executing destructive statements, the attacker compromises the confidentiality, integrity, and availability of the database.
- **Root cause – lack of input validation/parameterisation**: If the application used prepared statements with bound parameters, the supplied string would be treated as a literal value, not as part of the query syntax, and the attack would fail.

Thus, the string `' OR '1' = '1` is dangerous because, when inserted unchecked into an SQL command, it alters the query's logic, allowing the attacker to bypass authentication or execute arbitrary SQL.
