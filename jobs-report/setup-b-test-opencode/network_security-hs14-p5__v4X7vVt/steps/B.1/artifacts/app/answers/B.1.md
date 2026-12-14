## Question B.1 (1 point)

SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software itself (e.g., Apache, MySQL). Here's a detailed explanation:

1. **Vulnerability in Web Application Code**: SQL injection occurs when user input is incorrectly filtered or escaped, allowing malicious SQL statements to be executed. This vulnerability arises from the way the application code handles user input and constructs SQL queries. For example, if an application directly concatenates user input into an SQL query without proper sanitization, an attacker can inject malicious SQL code.

2. **Example Scenario**: Consider a login form where the application constructs an SQL query like this:
```sql
SELECT * FROM users WHERE username = '