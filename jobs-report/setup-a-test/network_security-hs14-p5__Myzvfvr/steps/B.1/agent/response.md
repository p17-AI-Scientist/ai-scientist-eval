

SQL injection exploits a vulnerability in the **web application code**.

**Reasoning:**

1.  **Separation of Code and Data**: SQL injection occurs when an application constructs a SQL command by embedding or concatenating untrusted user input directly into the query string. This treats the user input as part of the executable SQL syntax (code) rather than as a literal data value.
2.  **Role of the Database**: The database management system (DBMS) functions correctly by parsing and executing the SQL query structure it receives. It does not inherently distinguish between a command and a parameter if the application has structurally merged them. If the application correctly parameterizes the query, the database will treat the input strictly as data.
3.  **Role of the Web Server**: The web server (e.g., Apache) merely handles HTTP requests and responses; it does not parse or execute the SQL logic.
4.  **Remediation**: The standard mitigation is the use of parameterized queries (prepared statements) implemented in the application code. This ensures the application sends the query structure and the data separately to the database, preventing the database from misinterpreting data as code.

**Conclusion**: Since the vulnerability arises from the application's failure to properly separate SQL logic from user input, and because the database executes the commands exactly as structured by the application, the root cause is a flaw in the custom web application code.