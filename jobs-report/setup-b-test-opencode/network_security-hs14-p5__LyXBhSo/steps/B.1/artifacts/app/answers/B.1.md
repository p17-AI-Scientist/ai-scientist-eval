# Question B.1: SQL Injection

SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software itself (e.g., Apache or MySQL). Here's a detailed explanation:

1. **Vulnerability in Web Application Code**: SQL injection occurs when user input is incorrectly filtered or escaped, allowing malicious SQL statements to be executed. This vulnerability arises from the way the application code handles and processes user input. For example, if an application constructs SQL queries by directly concatenating user input into the query string without proper validation or sanitization, an attacker can inject malicious SQL code.

2. **Example Scenario**: Consider a login form where the application constructs a SQL query like this:
```sql
SELECT * FROM users WHERE username = '