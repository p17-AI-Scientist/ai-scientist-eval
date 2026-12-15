

Input strings such as `' OR '1' = '1` are a security risk because they exploit SQL's tokenization and parsing rules when user-supplied data is improperly concatenated into query strings without sanitization or parameterization.

In SQL, string literals are delimited by single quotes. When a vulnerable application constructs a query via string interpolation, for example:
```sql
SELECT * FROM users WHERE username = '<input>' AND password = '<password>';
```
and directly injects the payload `' OR '1' = '1`, the resulting executed command becomes:
```sql
SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '<password>';
```
The leading single quote terminates the `username` string literal prematurely. The appended `OR '1' = '1'` is then parsed as a SQL logical expression. Because `'1' = '1'` is a tautology (it always evaluates to true), it short-circuits the logical evaluation of the `WHERE` clause. Depending on SQL operator precedence and the surrounding query structure, this forces the condition to evaluate as true regardless of the provided password.

This fundamentally alters the query's intended semantics, causing the database to return unauthorized results—typically the first matching row (often an administrative account) or the entire table. The direct security consequence is a complete authentication bypass and potential large-scale data exfiltration. To prevent this, applications must use parameterized queries (prepared statements) or strict escaping, ensuring that user input is transmitted to the database engine strictly as data, never as executable SQL syntax.