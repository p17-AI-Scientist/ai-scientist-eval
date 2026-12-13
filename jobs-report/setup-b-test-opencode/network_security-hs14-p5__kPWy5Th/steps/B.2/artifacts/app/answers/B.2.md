## Question B.2 (1 point)

Input strings such as `' OR '1' = '1` pose a significant security risk for SQL if not properly checked due to the potential for SQL injection. Here's a detailed explanation of why these input strings are dangerous:

1. **SQL Injection**: SQL injection is a technique where an attacker can insert or "inject" malicious SQL code into an input field. This malicious code is then executed by the database, potentially allowing the attacker to manipulate the database in unintended ways.

2. **Example Scenario**: Consider a login form where the application constructs an SQL query like this:
```sql
SELECT * FROM users WHERE username = '$username' AND password = '$password'
```
If an attacker inputs `' OR '1' = '1` for the username and any value for the password, the resulting query becomes:
```sql
SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = 'anyvalue'
```
The condition `'1' = '1'` is always true, so the query effectively bypasses the password check and returns all users from the database.

3. **Logical Manipulation**: The input string `' OR '1' = '1` manipulates the logic of the SQL query. The `OR` operator ensures that even if the first condition (username check) fails, the second condition (`'1' = '1`) is always true. This allows the attacker to bypass authentication mechanisms and gain unauthorized access to the database.

4. **Data Exposure**: By exploiting SQL injection, attackers can access sensitive data stored in the database. This can include personal information, financial data, and other confidential information, leading to severe privacy and security breaches.

5. **Database Manipulation**: Beyond data exposure, SQL injection can also allow attackers to modify or delete data in the database. This can result in data corruption, loss of integrity, and other serious consequences for the application and its users.

### Conclusion

Input strings such as `' OR '1' = '1` are a security risk for SQL because they can be used to perform SQL injection attacks. These attacks exploit vulnerabilities in the application code to manipulate SQL queries, bypass authentication, access sensitive data, and manipulate the database. Proper input validation, sanitization, and the use of parameterized queries are essential to mitigate the risk of SQL injection and protect the integrity and security of the database.