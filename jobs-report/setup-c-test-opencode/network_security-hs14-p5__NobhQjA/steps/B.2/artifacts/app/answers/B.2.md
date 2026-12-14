## Question B.2 (1 point)

Input strings such as `' OR '1' = '1` are a security risk for SQL if not properly checked because they can be used to manipulate SQL queries in a way that allows an attacker to bypass authentication, extract data, or perform other malicious actions. This is known as SQL injection.

When an input string like `' OR '1' = '1` is not properly checked or sanitized, it can be concatenated into an SQL query, altering its logic. For example, consider the following SQL query that checks if a username and password are correct:

```sql
SELECT * FROM users WHERE username = '[username]' AND password = '[password]';
```

If the username input is `' OR '1' = '1` and the password input is anything, the query becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '[password]';
```

Since `'1' = '1'` is always true, the query will return all users in the database, effectively bypassing the authentication mechanism.

To prevent SQL injection, input strings should be properly checked and sanitized. This can be done by using parameterized queries or prepared statements, which separate the SQL code from the data, making it impossible for an attacker to inject malicious SQL code.