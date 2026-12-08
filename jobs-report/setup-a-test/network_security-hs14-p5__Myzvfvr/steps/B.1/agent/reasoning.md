The user wants me to answer Question B.1 from a "Network Security" exam about SQL Injection.
The answer should be written to `/app/answers/B.1.md`.
The format is Markdown.
The answer should be rigorous and explain whether SQL injection exploits a vulnerability in web application code or the web server/database.

SQL injection (SQLi) occurs when an application includes untrusted user input directly in a SQL query without proper sanitization or parameterization.
The vulnerability lies in how the application constructs the SQL query (i.e., concatenating strings instead of using parameterized queries).
The database server itself usually functions correctly by parsing and executing the query it receives. If the application correctly parameterizes the query, the database won't execute arbitrary SQL.
Therefore, the vulnerability is in the web application code.

I need to write a concise but rigorous explanation.

Structure:
1. Direct answer: It exploits a vulnerability in the web application code.
2. Explanation: SQL injection occurs when the application fails to properly separate code (SQL commands) from data (user input).
3. Database role: The database acts as intended by executing whatever command structure it receives. It doesn't inherently validate that a string meant to be a parameter is actually data.
4. Application role: The application is responsible for ensuring data is treated as data, not as executable code. Using string concatenation to build queries treats the input as part of the command structure.
5. Conclusion: It is a coding flaw, not a server/database flaw.

Drafting the response:
SQL injection exploits a vulnerability in the **web application code**.

Reasoning:
1. **Separation of Code and Data**: SQL injection occurs when an application constructs a SQL query by concatenating untrusted user input directly into the query string. This treats the input as part of the executable SQL command (code) rather than as data.
2. **Database Behavior**: The database management system (DBMS) functions correctly by executing the syntactically valid SQL query it receives. It does not inherently distinguish between a command and a parameter if the application has structurally merged them.
3. **Application Responsibility**: The vulnerability arises because the application code fails to use secure coding practices, such as parameterized queries (preparedStatement) or stored procedures. These mechanisms ensure that the DBMS parses the query structure first and treats user inputs strictly as data values.
4. **Conclusion**: Since the database executes the command exactly as structured by the application, the flaw lies in the application's failure to sanitize or parameterize inputs before passing them to the database.

This looks solid. I will format it as requested.
Check constraints: "Write your complete answer to `/app/answers/B.1.md` in Markdown". "Only this file is graded." "Give rigorous reasoning".

Final Polish:
Make sure to emphasize the distinction between the parser executing code vs the application feeding code to the parser.

Answer content:
SQL injection exploits a vulnerability in the **web application code**.

**Reasoning:**

1.  **Mechanism of Failure**: SQL injection occurs when an application constructs a SQL command by concatenating or embedding untrusted user input directly into the query string (e.g., using string concatenation or formatting). This causes the database engine to interpret the user input as part of the executable SQL syntax rather than as a parameter value.

2.  **Database Functionality**: The database management system (DBMS) typically executes exactly what it is told. If the application passes a maliciously crafted query like `SELECT * FROM users WHERE id = '1' OR 1=1;--'`, the DBMS parses and executes it according to standard SQL rules. The DBMS is not inherently vulnerable because it correctly processes the structure provided to it.

3.  **Mitigation via Application Logic**: The fix for SQL injection is applied entirely within the application layer (e.g., using parameterized queries or prepared statements). When prepared statements are used, the application sends the query structure separately from the data. The DBMS parses the structure first and then binds the data as literals. This separation prevents the injection.

4.  **Conclusion**: Because the vulnerability stems from the application's failure to properly separate code (SQL commands) from data (user inputs), and because the database functions correctly by executing the structure it receives, the root cause is a flaw in the custom web application code.

This covers all points. I will output the markdown content.
Wait, the prompt asks me to "Write your complete answer to `/app/answers/B.1.md`".
Since I cannot actually write files, I must output the content that *would be* in that file, or just the text of the answer.
The prompt says "Your reply is saved verbatim as that file."
So I just provide the Markdown text.

One detail: The prompt asks for "Question B.1 (1 point)".
I will just provide the answer text.

Let's refine the text for clarity and tone.
"SQL injection is an application-layer vulnerability."
"The web server (Apache/Nginx) acts as a proxy/transport and is not involved in the parsing of the SQL logic."
"The database (MySQL/PostgreSQL) parses and executes SQL. It assumes the caller (the application) is constructing valid queries."
"The application code is responsible for ensuring inputs are treated as data."

Final check of the generated text.
It seems accurate and rigorous.
I will write it out now.
End of thought process.
