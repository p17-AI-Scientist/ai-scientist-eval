

SQL injection exploits a vulnerability in the **web application code (custom code)**, not in the web server or database management system itself.

**Rigorous Reasoning:**

1. **Mechanism of the Attack:**  
   SQL injection occurs when an application takes user-supplied input and incorporates it directly into a SQL query string without proper sanitization or parameterization. For example, if the custom code constructs a query via string concatenation:
   ```python
   query = f"SELECT * FROM users WHERE username = '{user_input}'"
   ```
   An attacker can supply input such as `' OR '1'='1`, which alters the SQL statement's logic. The vulnerability lies in the application's failure to distinguish between code (SQL structure) and data (user input).

2. **Role of the Web Server and Database:**  
   Web servers (e.g., Apache, Nginx) and database management systems (e.g., MySQL, PostgreSQL) are designed to parse and execute SQL commands according to the SQL standard. They are not inherently vulnerable to SQL injection. If the database receives a syntactically valid SQL query, it executes it. The "malicious" portion of the input becomes executable SQL only because the application code failed to escape or parameterize it, effectively tricking the database into interpreting data as code.

3. **Remediation and Root Cause:**  
   Mitigating SQL injection requires changes to the application code, such as using parameterized queries/prepared statements or strict input validation. Since the fix involves modifying the custom code and not the server or database software, the root cause is definitively a flaw in the application's logic.

**Conclusion:**  
SQL injection is strictly an **application-layer vulnerability** stemming from insecure coding practices in the custom code. The web server and database simply execute the commands they receive; they do not possess the vulnerability themselves.