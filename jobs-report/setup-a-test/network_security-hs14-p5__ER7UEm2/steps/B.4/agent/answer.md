```markdown
The defence only rejects inputs containing the character `=`. It does not prevent other SQL boolean expressions that are always true. Therefore an attacker can use a tautology that contains no equals sign.

For the unsafe query

```sql
SELECT * FROM users
WHERE username = '$username' AND password = '$password';
```

the attacker can supply the username

```text
' OR TRUE -- 
```

(with a trailing space after `--`). This input contains no `=` character, so it passes the check. The resulting query becomes

```sql
SELECT * FROM users
WHERE username = '' OR TRUE -- ' AND password = '...';
```

The `-- ` starts an SQL comment, so the rest of the original query, including the password check, is ignored. The condition `username = '' OR TRUE` is always true, so the database returns user rows and the attacker bypasses authentication.

Other equivalent payloads without `=` include

```text
' OR 1 -- 
```

because a nonzero numeric value is truthy in many SQL databases, or

```text
' OR 'a' LIKE 'a
```

using the `LIKE` operator instead of `=`. The check for `=` is therefore ineffective: SQL has many comparison and boolean operators (`LIKE`, `IN`, `BETWEEN`, `IS`, `<`, `>`, `<>`, etc.) and truthy constants, so filtering only the equals sign does not stop SQL injection.

The correct defence remains prepared statements with bound parameters, which ensure that user input is always treated as data and never as SQL syntax.
```
