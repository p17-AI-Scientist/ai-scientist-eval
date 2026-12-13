Here's a thinking process:

1.  **Analyze User Input:**
   - **Topic:** Session State, SQL Injection (Network Security Exam)
   - **Question:** B.2 (1 point)
   - **Prompt:** "Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?"
   - **Format:** Markdown, rigorous reasoning, exact content for `/app/answers/B.2.md`
   - **Constraints:** I cannot run tools/code. Reply only with the exact content.

2.  **Identify Key Concepts:**
   - SQL Injection mechanism
   - Tautology/Always-true condition
   - Delimiter breaking (single quotes)
   - Query logic alteration
   - Authentication bypass / data extraction
   - Need to explain *why* it's a risk: it changes the SQL syntax/logic, turns data into code, creates a tautology that bypasses authentication/authorization, and executes unintended operations.

3.  **Structure the Answer:**
   - Direct answer/thesis statement
   - Explanation of SQL parsing vs. application logic
   - Breakdown of the specific payload: `' OR '1' = '1`
   - How it alters the query (provide an example)
   - Consequence: tautology leading to authentication bypass or data exposure
   - Conclusion summarizing the risk

4.  **Draft - Mental Refinement (Internal Monologue):**
   *Why is it a risk?* Because SQL engines parse everything in a single string as executable SQL code when concatenated by the app. The payload exploits this by:
   a) Terminating the intended string literal early with the first `'`
   b) Appending a logical OR condition that evaluates to TRUE (`'1' = '1'`)
   c) Often appending a comment (`--` or `#`) to ignore the rest of the original query (e.g., the closing quote)
   This transforms the query's WHERE clause from a specific filter into an always-true condition. The database returns all rows, bypassing authentication or exposing sensitive data. The core risk is the conflation of data and code, which allows an attacker to manipulate program logic.

   I need to make it rigorous, exam-style, and concise for 1 point.

   Structure:
   - Direct statement: It alters the intended SQL logic by exploiting the conflation of data and code.
   - Step-by-step breakdown of the payload's effect on a typical query.
   - Explain the tautology concept.
   - Explain the security consequence (auth bypass, data leakage).
   - Conclude.

   Let's draft it carefully.

   *Draft:*
   Input strings like `' OR '1' = '1` are a security risk because they exploit the **conflation of data and code** in dynamically constructed SQL queries, fundamentally altering the database's execution logic. 

   When an application naively concatenates user input into a SQL statement, the SQL engine cannot distinguish between intended data and malicious syntax. The payload works as follows:
   1. **String Termination:** The initial `'` closes the application's intended string literal.
   2. **Logical Injection:** ` OR '1' = '1` appends a new SQL condition. Since `'1' = '1'` is a tautology (always evaluates to true), the `OR` operator makes the entire `WHERE` clause evaluate to `TRUE` regardless of the original condition.
   3. **Comment Injection (often appended):** Attackers frequently add `--` or `#` to comment out trailing syntax (like the closing quote of the original query), preventing SQL syntax errors.

   **Consequence:** The database executes a logically altered query that returns all matching records instead of filtering them. In an authentication context, this bypasses password checks entirely (e.g., `SELECT * FROM users WHERE user='' OR 1=1--' AND pass='...'` matches the first user). In data retrieval contexts, it enables unauthorized mass data extraction. 

   The risk stems from the SQL engine's strict adherence to executing syntactically valid commands; once the injection succeeds, the database blindly executes the attacker-modified logic, leading to confidentiality, integrity, or availability violations.

5.  **Check against constraints:**
   - Topic: SQL Injection B.2
   - Points: 1 point (concise but rigorous)
   - Format: Markdown
   - Content: Exact answer for `/app/answers/B.2.md`
   - Reasoning: Rigorous, covers mechanism, tautology, consequence, and root cause.
   - Matches exam style.

   The draft looks solid. I will output it exactly as requested. No extra text. I'll make sure the formatting matches the prompt's request. I'll present it directly. All good.✅
   One minor adjustment: I'll ensure it's strictly formatted as requested, starting directly with the answer. I'll keep it tight. No fluff.
   Ready.✅
   Output matches the draft. 
   Proceeds. 
   [Output Generation] -> *Self-Correction/Verification during thought*: 
   The prompt says "Only this file is graded." and "Reply only with the exact content of the answer file". I will output just the markdown content.
   The draft is rigorous and covers the 1-point scope appropriately. It explains the syntax breaking, the tautology, the execution alteration, and the security impact. Perfect. 
   Output matches response. 
   Proceeds. 
   [Output Generation] -> *Output Generation* (matches the refined draft)
   `Input strings like...` etc.✅
   All constraints met.✅
   Proceeds. 
   [Final Check of the Prompt]: "Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?" -> Answer addresses exactly this. Uses markdown. Rigorous reasoning. Ready. 
   Output matches response. 
   *(Self-Correction/Note during drafting)*: I should make sure I don't add extra conversational filler. Just the markdown text.
   I will produce exactly the markdown content.✅
   [Output Generation] -> *Proceeds*
