## Question B.2 (1 point)

Input strings such as `' OR '1' = '1` pose a significant security risk for SQL if not properly checked due to the potential for SQL injection. Here's a detailed explanation of why these input strings are dangerous:

1. **SQL Injection**: SQL injection is a technique where an attacker can insert or "inject" malicious SQL code into an input field. This can manipulate the SQL queries that the application sends to the database, potentially allowing the attacker to bypass authentication, access unauthorized data, or even modify and delete data.

2. **Example Scenario**: Consider a login form where the application constructs an SQL query like this:
```sql
SELECT * FROM users WHERE username = '