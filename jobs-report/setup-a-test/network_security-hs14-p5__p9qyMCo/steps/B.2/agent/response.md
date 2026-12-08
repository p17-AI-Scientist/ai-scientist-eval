

The input string `' OR '1' = '1` is a security risk because it manipulates the logical structure of a SQL query, turning a restrictive filter into a tautology that bypasses data access controls.

In a vulnerable web application, user input is often concatenated directly into SQL queries. Consider a typical authentication query constructed as follows:

```sql
SELECT * FROM Users WHERE username = 'USER_INPUT' AND password = 'PASSWORD_INPUT'
```

If an attacker provides `' OR '1' = '1` as the `USER_INPUT`, the resulting SQL statement becomes:

```sql
SELECT * FROM Users WHERE username = '' OR '1' = '1' AND password = '...'
```

The rigorous reasoning for why this compromises security is as follows:

1.  **String Termination**: The single quote (`'`) at the beginning of the payload closes the original string literal intended for the `username` column. This leaves the SQL parser "floating" within the syntax of the query, allowing the attacker to inject new SQL logic.
2.  **Logical Manipulation**: The attacker appends the `OR` operator followed by a new condition (`'1' = '1'`). In SQL, the `OR` logical operator evaluates to `TRUE` if at least one of its operands is `TRUE`.
3.  **Tautology Evaluation**: The expression `'1' = '1'` is a mathematical and logical tautology. It evaluates to `TRUE` for every single row in the database because the literal string "1" is always equal to itself.
4.  **Impact on Query Execution**: Because the second part of the `WHERE` clause is always `TRUE`, the database engine returns every record in the `Users` table, regardless of the password provided or the specific username intended. This effectively bypasses authentication mechanisms (allowing the attacker to log in as any user) or exposes the entire contents of the database.