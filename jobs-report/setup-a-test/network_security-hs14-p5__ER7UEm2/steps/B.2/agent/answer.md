```markdown
A string such as `' OR '1' = '1` is dangerous because it contains SQL syntax that can change the meaning of a query when the application concatenates user input directly into SQL.

For example, consider an authentication query built unsafely:

```sql
SELECT * FROM users
WHERE username = '$username' AND password = '$password';
```

If an attacker supplies the username

```text
' OR '1' = '1
```

and any password, the resulting query becomes

```sql
SELECT * FROM users
WHERE username = '' OR '1' = '1' AND password = '...';
```

Because `'1' = '1'` is always true, the `WHERE` clause can evaluate to true for rows even when the username/password do not match. The attacker can also use comment syntax such as `--` to remove the remaining password check:

```sql
SELECT * FROM users
WHERE username = '' OR '1' = '1' --' AND password = '...';
```

The database then returns rows without a valid password check, allowing authentication bypass or unauthorized data access.

The risk arises because the application fails to separate SQL code from data. The attacker-supplied quote closes the intended string literal, and the following `OR '1' = '1` is interpreted by the database as part of the SQL command. Proper defenses, especially prepared statements with bound parameters, prevent this by ensuring the input is treated strictly as a data value and never as SQL syntax.
```
