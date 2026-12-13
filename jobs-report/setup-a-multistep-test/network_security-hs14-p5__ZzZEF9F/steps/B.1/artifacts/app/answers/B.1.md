SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software itself. Here's the reasoning:

1. **Vulnerability Origin**: SQL injection occurs when user-supplied input is incorrectly filtered or escaped and is directly included in SQL statements. This is a result of improper handling of user input within the application code.

2. **Application Code Responsibility**: It is the responsibility of the web application code to properly sanitize, validate, and escape user input before incorporating it into SQL queries. Failure to do so results in the vulnerability that allows SQL injection attacks.

3. **Web Server/Database Role**: While the web server and database software execute the SQL queries, they do not inherently contain the vulnerability. They operate based on the commands they receive. The vulnerability arises from how the application code constructs and handles these commands.

4. **Example**: Consider a login form that takes a username and password. If the application code directly concatenates these inputs into an SQL query like `SELECT * FROM users WHERE username = '$username' AND password = '$password'`, without proper sanitization, an attacker can inject malicious SQL code. This is a flaw in the application's handling of input, not in the database software.

5. **Mitigation**: Best practices to prevent SQL injection, such as using prepared statements with parameterized queries, stored procedures, or ORM (Object-Relational Mapping) tools, are implemented within the application code to ensure that user input is properly handled and separated from the SQL command structure.

In summary, SQL injection exploits vulnerabilities introduced by the web application code through improper handling of user input, rather than flaws in the web server or database software.
