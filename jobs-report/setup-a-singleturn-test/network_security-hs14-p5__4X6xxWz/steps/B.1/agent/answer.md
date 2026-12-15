SQL injection primarily exploits a vulnerability in the web application code (custom code) rather than the web server or database software itself. Here's why:

1. **Web Application Code Vulnerability**: SQL injection occurs when user-supplied input is incorrectly filtered for string literal escape characters and then passed to an SQL query interpreter as a part of the SQL command or query. This is typically a result of poor coding practices in the web application, such as not using parameterized queries or prepared statements.

2. **Web Server/Database Software**: While the web server or database software may have vulnerabilities, SQL injection is not one of them. The database software is designed to execute SQL commands, and it does so securely when the commands are properly constructed. The issue arises when the web application code fails to properly sanitize user input before incorporating it into SQL queries.

3. **Example**: Consider a login form where the username and password are directly concatenated into an SQL query like this: `SELECT * FROM users WHERE username = '$username' AND password = '$password'`. If the application does not properly sanitize the input, an attacker could input a username like `admin' --` which would result in the query becoming `SELECT * FROM users WHERE username = 'admin' --' AND password = ''`, effectively bypassing the password check. This vulnerability is in the application code, not the database software.

In summary, SQL injection exploits vulnerabilities in the web application code that fail to properly handle and sanitize user input before using it in SQL queries.
