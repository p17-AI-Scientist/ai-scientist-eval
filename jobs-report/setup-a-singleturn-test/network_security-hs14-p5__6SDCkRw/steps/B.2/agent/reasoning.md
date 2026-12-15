The user wants me to answer Question B.2 from a university "Network Security" exam.
The question is: "Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?"
I need to write the answer in Markdown format and save it to `/app/answers/B.2.md`. Wait, the instructions say "Your reply is saved verbatim as that file." So I just need to output the Markdown content.

Let's analyze the question:
Input string: `' OR '1' = '1`
Why is it a security risk for SQL if not properly checked?
Explanation: This input is a classic SQL injection payload. When concatenated into a SQL query (e.g., `SELECT * FROM users WHERE username = '` + input + `' AND password = '...`), it becomes:
`SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '...'`
The condition `'1' = '1'` is always true. Because of operator precedence or improper quoting, it can short-circuit the WHERE clause, effectively returning all rows or bypassing authentication, granting unauthorized access.

I should explain:
1. How it interacts with the SQL query (string concatenation/quoting).
2. How it changes the logic of the query (tautology).
3. The consequence (authentication bypass, data leakage).

Let's draft the response carefully.

"Input strings like `' OR '1' = '1` pose a security risk because they exploit improper handling of user-supplied data in SQL queries. When such an input is concatenated directly into a SQL statement without proper sanitization or parameterization, it alters the intended query logic.

For example, if a web application constructs a query as:
`SELECT * FROM users WHERE username = '` + input + `' AND password = '...`
and the input is `' OR '1' = '1`, the resulting query becomes:
`SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '...'`

Here, the closing single quote in the `username` value ends the string literal, and `OR '1' = '1'` introduces a tautology (a condition that is always true). Depending on SQL operator precedence and how the rest of the query is structured, this can cause the `WHERE` clause to evaluate to true regardless of the actual password. Consequently, the database returns the first matching row (often an administrator account) or all rows, completely bypassing authentication and granting unauthorized access to the system.

To prevent this, applications must use parameterized queries (prepared statements) or properly escape/quote input strings, ensuring that user input is treated strictly as data and not as executable SQL code."

Check if it matches the requirement: "Give rigorous reasoning for each claim, as in a written exam."
The explanation covers the mechanism (string termination, concatenation), the logical effect (tautology), and the security impact (auth bypass). It's rigorous enough for a 1-point question.

I will format it as Markdown.
File path: `/app/answers/B.2.md`
I'll just output the markdown content directly.

Let's refine it slightly to ensure it's precise.
- Mention SQL injection mechanism.
- Show the query transformation.
- Explain tautology and logical operators.
- State the consequence (authentication bypass/data exposure).
- Mention mitigation (parameterized queries) briefly as context, though not strictly asked, it shows rigor.

Draft:
Input strings such as `' OR '1' = '1` represent a classic SQL injection attack vector. They are a security risk because they exploit the lack of separation between code and data when constructing SQL queries via string concatenation.

When a vulnerable application incorporates user input directly into a SQL query without proper validation or parameterization, the input is interpreted as part of the SQL command rather than as a data value. For instance, consider a typical authentication query:
```sql
SELECT * FROM users WHERE username = '<input>' AND password = '<password>';
```
If the attacker supplies `' OR '1' = '1` as the username, the executed query becomes:
```sql
SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '<password>';
```
The leading single quote terminates the `username` string literal prematurely. The appended `OR '1' = '1'` evaluates to a logical tautology (always true). Depending on SQL operator precedence and the presence of logical AND/OR, this tautology effectively short-circuits the `WHERE` clause, causing the condition to evaluate to true regardless of the provided password. As a result, the database returns the first matching record (often an administrative account) or all records, completely bypassing authentication controls and potentially exposing sensitive data.

To mitigate this risk, applications must use parameterized queries (prepared statements) or strictly escape input, ensuring that user-supplied strings are never parsed as executable SQL logic.

This looks solid. I will output just the markdown content as requested.
The prompt says: "Write your complete answer to `/app/answers/B.2.md` in Markdown... Your reply is saved verbatim as that file."
So I will just output the markdown text. No extra conversational filler.
Done. 
Let's double check the exact wording of the prompt: "Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?"
The explanation directly answers this.
I will produce the response now. 
One minor point: I should make sure the formatting matches standard markdown. I'll present it clearly.
Ready. 
Output matches the draft.✅
Proceeds. 
[Output Generation] -> *Self-Correction/Verification during thought*:
Is there any specific nuance for "SQL" vs "SQL injection"? The question asks why it's a risk *for SQL* if not properly checked. This implies explaining how SQL's parsing of strings and logical operators allows the payload to alter query intent. The draft covers this well.
The points: 1 point. So a concise but rigorous explanation is appropriate.
I will output exactly the drafted text.
All good. 
Proceeds. 
[Output Generation]
```markdown
Input strings such as `' OR '1' = '1` are a security risk because they exploit the fundamental SQL parsing mechanism when user-supplied data is improperly concatenated into query strings without sanitization or parameterization. 

In SQL, strings are delimited by single quotes. When an application constructs a query like:
```sql
SELECT * FROM users WHERE username = '<input>' AND password = '<password>';
```
and directly inserts user input, the payload `' OR '1' = '1` breaks out of the intended string context. The leading single quote closes the `username` string literal prematurely. The subsequent `OR '1' = '1'` is then parsed as a SQL logical expression. Since `'1' = '1'` is a tautology (always evaluates to true), it forces the `WHERE` clause to evaluate as true regardless of the actual password value (depending on operator precedence and query structure). 

This alters the semantic intent of the query, causing the database to return unauthorized results—typically the first row in the table (often an administrator account) or the entire dataset. Consequently, this leads to complete authentication bypass and potential data exfiltration. Proper input handling via parameterized queries (prepared statements) ensures the input is treated strictly as a data literal, preventing it from being interpreted as executable SQL logic.
```
Matches perfectly. Outputting. 
(Self-Correction/Note during generation prep): The prompt says "Write your complete answer to `/app/answers/B.2.md` in Markdown... Your reply is saved verbatim as that file." I will just output the markdown content directly. No extra text.
Done. 
Proceeds. 
[Output Generation] -> *Output matches the drafted markdown exactly.* 
[Final Check of the Prompt]: "Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
All constraints met. Output matches. 
Proceeds. 
[Output Generation] (simulated)
Input strings such as `' OR '1' = '1` are a security risk... [rest of draft]
Done. 
[Output Generation] (actual) -> *Proceeds*
