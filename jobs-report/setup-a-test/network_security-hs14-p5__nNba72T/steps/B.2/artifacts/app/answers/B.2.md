An input such as `' OR '1' = '1` is dangerous because SQL is not a data format with a fixed grammar for “just a string”; the database parses the entire submitted text as SQL. If an application builds a query by concatenating untrusted input, the input can change the query’s syntax and logic.

For example, a vulnerable login check might be written as:

```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
```

If `username` is exactly `' OR '1' = '1`, the resulting SQL becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '...'
```

The leading `'` closes the string literal that the programmer intended to contain the username. The `OR '1' = '1'` then becomes part of the SQL condition. Since `'1' = '1'` is always true, the `WHERE` clause can evaluate to true for rows even when the username or password is wrong. Depending on operator precedence and the exact query, this can bypass authentication or return unintended rows.

The core problem is that the application has failed to keep code and data separate. The attacker’s text is interpreted as SQL syntax rather than as an ordinary string value. Proper defenses are parameterized queries or prepared statements, which send the SQL structure separately from the values, together with input validation and least-privilege database permissions.
