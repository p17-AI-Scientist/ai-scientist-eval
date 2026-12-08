

SQL injection exploits a vulnerability in the **web application code (custom code)**, not in the web server or database software.

**Reasoning:**
The database management system (DBMS) is explicitly designed to parse and execute Structured Query Language (SQL) commands exactly as they are received from a client. The DBMS does not distinguish between intended business logic and malicious user data; it simply executes syntactically correct SQL instructions. 

The vulnerability arises specifically within the application layer when the developer fails to properly sanitize, validate, or parameterize user-supplied input before incorporating it into a dynamically constructed SQL query. When the application employs unsafe coding practices—such as direct string concatenation or formatting—to build SQL commands, an attacker can inject syntactically valid SQL fragments that alter the original query's intended logic. Because the security flaw lies entirely in how the application constructs the SQL command rather than in the parsing or execution engine of the database itself, SQL injection is strictly a vulnerability of the custom application code.