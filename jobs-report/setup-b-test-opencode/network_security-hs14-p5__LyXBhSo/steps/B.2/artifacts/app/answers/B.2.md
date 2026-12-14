# Question B.2: SQL Injection

Input strings such as `' OR '1' = '1` are a security risk for SQL if not properly checked because they can manipulate the structure and logic of SQL queries, leading to unauthorized access or data manipulation. Here's a detailed explanation:

1. **SQL Query Manipulation**: When user input is directly concatenated into an SQL query without proper validation or sanitization, an attacker can inject SQL code that alters the intended logic of the query. For example, consider a login form where the application constructs a SQL query like this:
```sql
SELECT * FROM users WHERE username = '