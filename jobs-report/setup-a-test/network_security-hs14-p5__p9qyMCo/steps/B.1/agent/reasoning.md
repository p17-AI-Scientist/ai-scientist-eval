The user wants an answer to Question B.1 about SQL Injection.
Question B.1 asks whether SQL injection exploits a vulnerability in web application code (custom code) or in the web server/database (e.g., Apache/MySQL), and requires an explanation.

SQL injection occurs when an attacker is able to insert a series of SQL statements into a "parameter" list through lack of input filtering or sanitization in web application code. It happens when user-supplied input is concatenated directly into an SQL query without proper parameterization.

Therefore, SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software itself. Databases are designed to execute SQL; the vulnerability lies in how the application constructs the SQL command string.

Let's draft the response.
It exploits a vulnerability in the web application code (custom code).
Explanation: SQL injection occurs because the web application fails to properly validate, filter, or parameterize user-supplied input before incorporating it into an SQL query string. The database server executes whatever SQL command is sent to it; it does not distinguish between intended logic and maliciously injected commands if they are syntactically correct. Thus, the flaw is in the application's logic for building SQL queries (e.g., string concatenation instead of prepared statements), not in the database or web server software.

Let's refine the wording to be rigorous and exam-appropriate.
"SQL injection exploits a vulnerability in the **web application code (custom code)**, not in the web server or database."
"Reasoning: The database management system (DBMS) is designed to parse and execute valid SQL commands exactly as they are received. It does not inherently distinguish between legitimate query logic and malicious data. The vulnerability arises when the application developer fails to properly sanitize, validate, or parameterize user-supplied input before embedding it into a dynamically constructed SQL query string. By concatenating untrusted data directly into the SQL command, the attacker can alter the query's intended logic. Therefore, the security flaw lies entirely in the application's code (e.g., using string formatting or concatenation instead of parameterized queries), while the web server and database function as intended."

This perfectly answers the question. I will format it in Markdown and output it exactly as requested. No extra text.

Format requirements:
- Markdown
- Write complete answer to `/app/answers/B.1.md`
- Give rigorous reasoning for each claim, as in a written exam.
- Only this file is graded.

I will provide just the content of the markdown file.
Content:
SQL injection exploits a vulnerability in the **web application code (custom code)**, not in the web server or database software.

**Reasoning:**
The database management system (DBMS) is explicitly designed to parse and execute Structured Query Language (SQL) commands exactly as they are received from a client. The DBMS does not distinguish between intended business logic and malicious user data; it simply executes syntactically correct SQL. 

The vulnerability arises specifically within the application layer when the developer fails to properly sanitize, validate, or parameterize user-supplied input before incorporating it into a dynamically constructed SQL query. When the application uses unsafe practices—such as string concatenation or formatting—to build SQL commands, the attacker can inject syntactically valid SQL fragments that alter the original query's logic. Because the flaw lies entirely in how the application constructs the SQL command rather than in the parsing or execution engine of the database itself, SQL injection is strictly a vulnerability of the custom application code.
