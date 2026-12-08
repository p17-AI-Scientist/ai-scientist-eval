The check for the literal substring `' OR '` is a syntactic blacklist, and SQL allows many equivalent ways to write the same query. An attacker can avoid the exact substring while still producing valid SQL.

For example, submit:

```sql
'/**/OR/**/'1'='1'-- -
```

If the vulnerable query is

```sql
SELECT * FROM users
WHERE username = '<input>' AND password = '<password>';
```

then substituting the input gives

```sql
SELECT * FROM users
WHERE username = ''/**/OR/**/'1'='1'-- -' AND password = '<password>';
```

In SQL, `/**/` is a comment that can serve as whitespace between tokens, so the database effectively parses

```sql
username = '' OR '1'='1'
```

which is always true, and the trailing `-- -` comments out the rest of the original query, including the password check. The submitted input does **not** contain the exact substring `' OR '`, because the spaces around `OR` have been replaced by `/**/`.

Other variants work for the same reason: SQL keywords are case-insensitive, so `' oR '` may evade a case-sensitive filter; tabs or newlines may evade a filter that checks only literal spaces; and other comment forms such as `#` in MySQL can also be used. The underlying problem is that filtering one textual pattern does not prevent SQL injection. The robust defense is to use parameterized queries or prepared statements so that user input is always treated as data, never as SQL syntax.
