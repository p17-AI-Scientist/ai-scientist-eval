The user wants me to answer a university exam question about SQL Injection.
Specifically, Question B.1 asks whether SQL injection exploits a vulnerability in the web application code (custom code) or in the web server/database (e.g., Apache/MySQL). I need to explain my answer rigorously.

Key points to cover:
1. SQL injection is an application-layer attack.
2. It exploits poor handling of user input in the application code (e.g., string concatenation instead of parameterized queries).
3. The web server (Apache) and database (MySQL) are not inherently vulnerable to SQL injection; they function as designed. The vulnerability lies in how the application constructs SQL queries.
4. Therefore, it exploits a vulnerability in the custom code.

Structure of the answer:
- Direct answer: It exploits a vulnerability in the web application code (custom code).
- Explanation:
  - Define SQL injection: inserting malicious SQL code via user inputs.
  - Explain the mechanism: the application code incorrectly concatenates user input into SQL query strings, causing the database to interpret the input as part of the SQL command.
  - Contrast with server/database: The server and database engines themselves are not vulnerable if used correctly. The vulnerability is in the logic of the application code that fails to sanitize or parameterize queries.
- Conclusion: Reiterate that it is a flaw in the custom code's handling of user input.

Drafting the response in Markdown for `/app/answers/B.1.md`.

Check constraints:
- Write complete answer to `/app/answers/B.1.md`.
- Markdown format.
- Rigorous reasoning.
- Only this file is graded.

I will output the markdown content exactly as requested.
No tools, just text.
The answer should be concise but rigorous.

Content:
SQL injection exploits a vulnerability in the **web application code (custom code)**, not in the web server or database management system itself.

**Reasoning:**
1. **Mechanism of Exploitation:** SQL injection occurs when an application takes user-supplied input and incorporates it directly into a SQL query string without proper sanitization or parameterization. For example, if the custom code constructs a query like `f"SELECT * FROM users WHERE username = '{user_input}'"`, a malicious input like `' OR '1'='1` alters the query's logic. The vulnerability lies in the application's failure to distinguish between code (SQL) and data (user input).

2. **Role of Web Server/Database:** Web servers (e.g., Apache) and databases (e.g., MySQL) are robust software components designed to parse and execute SQL commands. They are not inherently vulnerable to SQL injection. If the database receives a syntactically valid SQL query, it executes it. The "malicious" part of the input becomes valid SQL code only because the application code failed to escape or parameterize it.

3. **Remediation:** Fixing SQL injection requires changes to the application code (e.g., using parameterized queries/prepared statements or input validation), not changes to the web server or database configuration. This confirms that the root cause is a flaw in the custom code's logic.

Thus, SQL injection is strictly an application-layer vulnerability stemming from insecure coding practices.
