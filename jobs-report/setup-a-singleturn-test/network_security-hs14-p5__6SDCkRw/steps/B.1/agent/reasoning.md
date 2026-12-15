The user wants me to answer Question B.1 from a "Network Security" exam.
Question: "Does SQL injection exploit a vulnerability in the web application code (custom code) or in the web server/database (eg. Apache/MySQL)? Explain your answer."

This is a standard question about SQL injection (SQLi).
SQL injection occurs when an attacker is able to insert SQL commands into an input field (e.g., login form, search box) which is then concatenated into a SQL query without proper sanitization.
This flaw exists in the application code (the custom code that constructs SQL queries dynamically using user input) rather than in the web server or the database software itself. The database software correctly executes whatever query it receives; it's the application's failure to use parameterized queries or properly escape inputs that causes the vulnerability.

So the answer should state:
- It exploits a vulnerability in the web application code (custom code).
- Explanation: SQL injection happens when the application concatenates user-supplied input directly into SQL queries without proper validation, escaping, or using parameterized queries. The database and web server simply execute the query as received. The flaw is in how the application constructs the query, not in the underlying server or database software.

Let's format it as Markdown and save it mentally to `/app/answers/B.1.md`.
Wait, the prompt says "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for".
So I will just output the Markdown content.

Content:
SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software.

Explanation:
SQL injection occurs when an application constructs SQL queries by directly concatenating or interpolating unsanitized user-supplied input into the query string. The underlying database management system (DBMS) and web server are designed to execute the exact SQL statements they receive; they do not inherently trust or mistrust the syntax of the query. The vulnerability arises solely from the application developer's failure to implement secure coding practices, such as using parameterized queries (prepared statements) or properly escaping/sanitizing user inputs. Therefore, the flaw lies in the custom application logic that improperly handles data before sending it to the database.

Check length and rigor. It's concise and directly answers the question with rigorous reasoning.
Matches typical exam answer expectations.
I will output exactly this text.
No extra formatting requested other than Markdown.
Done. 
Let's produce the output. 
Self-Correction/Verification during thought: 
The prompt says "Write your complete answer to `/app/answers/B.1.md` in Markdown... Only this file is graded."
Since I can't write to files, I will just output the raw markdown content.
The text is solid.
Proceeds. 
Output matches the drafted response. 
All good. 
Output generation. 
[Done]
