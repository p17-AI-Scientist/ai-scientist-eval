The string `' OR '1' = '1` is dangerous because it contains SQL syntax: a single quote that can terminate a string literal, the boolean operator `OR`, and a tautology `'1' = '1` that is always true.

If an application builds SQL by concatenating unchecked input, for example:

```sql
SELECT * FROM users WHERE username = '<input>';
```

and `<input>` is `' OR '1' = '1`, the resulting query becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1' = '1';
```

The database parses this as a valid query whose `WHERE` clause is always true, so it may return every row in the table instead of only the intended user. In a login query such as:

```sql
SELECT * FROM users WHERE username = '<user>' AND password = '<pass>';
```

injecting the same string can alter the query’s logic so that the condition becomes true regardless of the intended username/password check (or, depending on the exact query structure and SQL precedence, can return unintended rows). The risk is therefore that untrusted input is interpreted as SQL code rather than as data, enabling authentication bypass, data disclosure, or modification. Proper defenses—parameterized queries/prepared statements, correct escaping, and input validation—prevent the input from changing the SQL statement’s structure.
