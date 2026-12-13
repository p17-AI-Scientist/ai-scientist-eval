## Question B.1 (1 point)

SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software (e.g., Apache, MySQL). Here's a detailed explanation:

1. **Vulnerability in Web Application Code**: SQL injection occurs when user input is improperly handled and directly incorporated into SQL queries without proper sanitization or parameterization. This vulnerability arises from the way the application code constructs and executes SQL queries.

2. **Role of User Input**: In a typical SQL injection attack, the attacker provides malicious input through user input fields (e.g., login forms, search boxes). If the application code does not validate or sanitize this input, it can be used to manipulate the SQL queries in unintended ways.

3. **Example Scenario**: Consider a login form where the application code constructs an SQL query like this:
```sql
SELECT * FROM users WHERE username = '$username' AND password = '$password'
```
If the application directly interpolates the `$username` and `$password` variables into the query without sanitization, an attacker could input values like `admin' --` for the username and any value for the password. This would result in the following query:
```sql
SELECT * FROM users WHERE username = 'admin' --' AND password = 'anyvalue'
```
The `--` comments out the rest of the query, allowing the attacker to bypass the password check and log in as the admin user.

4. **Web Server/Database Software**: The web server (e.g., Apache) and database software (e.g., MySQL) are generally secure and follow established protocols. The vulnerability lies in how the application code interacts with these components, not in the components themselves.

### Conclusion

SQL injection exploits vulnerabilities in the web application code due to improper handling of user input. It is the responsibility of the application developers to implement proper sanitization, validation, and parameterization techniques to prevent such attacks. The web server and database software are not inherently vulnerable to SQL injection; the issue arises from the application's interaction with these components.