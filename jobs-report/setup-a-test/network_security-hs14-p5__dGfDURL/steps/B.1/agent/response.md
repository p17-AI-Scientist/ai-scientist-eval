

Question B.1

SQL injection exploits a vulnerability in the **web application code** (custom code), not in the web server or database engine.

**Explanation:**

1.  **Application-Level Logic Failure**: SQL injection occurs when the application constructs a database query by concatenating raw user input directly into the SQL command string. This is a logic error where the programmer fails to separate **executable code** (SQL structure) from **user data**.
    *   *Example*: `query = "SELECT * FROM users WHERE username = '" + request.args["username"] + "'"`
    *   If `request.args["username"]` contains SQL syntax (e.g., `' OR '1'='1`), the resulting string becomes a valid but malicious SQL command.

2.  **Role of the Database**: The database engine functions as a command processor. Its responsibility is to parse and execute the SQL statements it receives according to the SQL standard. It does not validate the *intent* of the query or ensure that data is not being interpreted as code. If the application sends a maliciously constructed but syntactically valid SQL command, the database will execute it. The database is simply executing the command provided to it by the application.

3.  **Remediation**: The vulnerability is entirely fixable within the application layer. The standard mitigation is to use **parameterized queries** (prepared statements). This ensures that user input is strictly treated as data and cannot alter the query structure. Because the web server and database engine do not require modification to prevent the attack, the vulnerability resides in the web application code.