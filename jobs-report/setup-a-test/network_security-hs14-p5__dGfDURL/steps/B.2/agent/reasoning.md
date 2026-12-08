The user wants an answer to Question B.2 of a Network Security exam.
Question: Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?
Format: `/app/answers/B.2.md` in Markdown.
Content: Rigorous reasoning.

Analysis:
The string `' OR '1' = '1` is a classic SQL injection payload.
The reason it is a risk is due to **SQL injection** (specifically, the lack of separation between code and data).
When a web application constructs a SQL query by concatenating user input into a SQL string, the database interprets the input as part of the SQL syntax rather than just data.
In the specific example `' OR '1' = '1`, if inserted into a query like `SELECT * FROM users WHERE name = '[INPUT]'`, it becomes `SELECT * FROM users WHERE name = '' OR '1' = '1'`.
Since `'1' = '1'` is always true, the `OR` operator makes the `WHERE` clause always evaluate to true.
This bypasses authentication or retrieves all records.
The risk arises because the database treats the input as executable code.

Drafting the response:
- State that the risk is due to SQL injection.
- Explain the mechanism: concatenation of user input with SQL commands.
- Show how the payload alters the logical structure of the query.
- Explain the consequence: tautology (always true condition), leading to authentication bypass or data leakage.
- Conclude that the database executes the injected SQL logic.

Structure:
1. Identify the vulnerability: SQL Injection via input concatenation.
2. Demonstrate the attack: Show the resulting SQL query.
3. Explain the logic: The `OR '1'='1` creates a tautology.
4. Result: Unauthenticated access or data exfiltration.

Refining the explanation:
The core issue is that the database engine cannot distinguish between data and code when the application constructs queries via string concatenation. The string `' OR '1' = '1` contains valid SQL syntax (a string literal, the OR operator, and a boolean expression). When the application blindly appends this string to a query, the database parses it as a modification of the query's logic.

Example construction:
Original query: `SELECT * FROM Users WHERE Name = '` + userInput + `'`
Injected userInput: `' OR '1' = '1`
Resulting query: `SELECT * FROM Users WHERE Name = '' OR '1' = '1'`

Since `'1' = '1'` is always true, the `WHERE` clause becomes `False OR True`, which evaluates to `True`. Consequently, the database returns all rows, allowing the attacker to bypass authentication or dump the database.

Final check of the prompt requirements:
- Markdown format.
- `/app/answers/B.2.md`.
- Rigorous reasoning.
- Only this file is graded.

The response should be the content of that file.

Content:
The string `' OR '1' = '1` represents a **SQL injection attack** payload. It poses a security risk because it exploits the failure to distinguish between **executable SQL code** and **user data** during query construction.

When a web application constructs a SQL query by concatenating user input directly into a SQL string without validation or parameterization, the database engine processes the input as part of the SQL syntax.

Consider a typical authentication query:
```sql
SELECT * FROM Users WHERE Username = '' AND Password = ''
```

If an attacker inputs `' OR '1' = '1` into the password field, the resulting query becomes:
```sql
SELECT * FROM Users WHERE Username = '' AND Password = '' OR '1' = '1'
```

**Logical Analysis:**
1. The SQL engine parses the input `' OR '1' = '1` as valid SQL syntax:
   - `'` terminates the original string literal.
   - `OR` introduces a logical disjunction.
   - `'1' = '1'` is a boolean expression that evaluates to `True` (a tautology).
2. Because the condition `'1' = '1'` is always true, the entire `WHERE` clause evaluates to `True`, regardless of the actual username or password provided.
3. The database executes the query and returns the first record found (typically an administrator account), granting the attacker unauthorized access.

**Conclusion:**
The risk stems from the application blindly trusting user input as data. If the application properly checks or sanitizes the input (or uses parameterized queries), the database would treat the input as a literal string value to match against, and the injection would fail. Without such checks, the input is interpreted as code, altering the application's logic.

This looks good. I will output just the content as requested.
Format: Markdown.
Location: `/app/answers/B.2.md`.

Wait, the prompt asks me to "Reply only with the exact content of the answer file".
So I will output the text that goes into B.2.md.

Text:
The string `' OR '1' = '1` is a classic **SQL injection** payload. It is a security risk because it exploits the failure to separate **SQL code** from **user data**.

When a web application constructs database queries by concatenating raw user input into SQL strings, it assumes that all input is strictly data. However, if the application fails to validate or sanitize the input, the database engine treats the input as executable SQL syntax.

**Mechanism of the Attack:**
Assume the application constructs a query to check credentials as follows:
```sql
SELECT * FROM Users WHERE Username = 'alice' AND Password = '[INPUT]'
```

If the attacker provides `' OR '1' = '1` as the input, the resulting query becomes:
```sql
SELECT * FROM Users WHERE Username = 'alice' AND Password = '' OR '1' = '1'
```

**Logical Consequence:**
1. The input `'` closes the original password string literal.
2. The sequence `OR '1' = '1'` introduces a new logical condition that is always `True` (a tautology).
3. The `WHERE` clause now evaluates to `False OR True`, which simplifies to `True`.
4. The database returns the first matching row (often an administrative user), bypassing authentication checks entirely.

**Conclusion:**
The risk exists because the application allows user-controlled syntax to alter the execution flow of the SQL command. Proper input checking or the use of parameterized queries would force the database to treat the input as a literal string value, rendering the injection ineffective.

I will write this out clearly.

One minor point: The prompt asks "Why are input strings such as... a security risk... if not properly checked?".
The "if not properly checked" part implies the context of a vulnerable application (string concatenation). I should mention that.

Final Polish:
The input string `' OR '1' = '1` exploits a **SQL injection** vulnerability. It is a security risk because it allows an attacker to alter the logical structure of a database query when the application fails to distinguish between **code** and **data**.

In a vulnerable application, user input is often concatenated directly into a SQL command string. If this string is used in a password check, the resulting query might look like this:
```sql
SELECT * FROM Users WHERE Username = 'alice' AND Password = '[INPUT]'
```

When the input `' OR '1' = '1` is substituted, the query becomes:
```sql
SELECT * FROM Users WHERE Username = 'alice' AND Password = '' OR '1' = '1'
```

**Why this is a risk:**
1. **Syntax Injection**: The first quote `'` terminates the password string. The subsequent `OR` and `'1' = '1` are interpreted as valid SQL operators and expressions, not as text data.
2. **Tautology Creation**: The expression `'1' = '1'` is logically always `True`.
3. **Logic Alteration**: Due to SQL operator precedence (or standard `AND`/`OR` logic), the condition effectively becomes `(... AND False) OR True`, causing the entire `WHERE` clause to evaluate to `True`.

Consequently, the database returns a valid user record (often the first one, such as 'admin') without requiring the correct password. This leads to **authentication bypass**.

If the input were "properly checked" (e.g., via parameterized queries), the database would treat the entire input as a literal string value. Since no password matches the string `' OR '1' = '1`, the query would correctly return `False`.

This looks complete.

Double check the prompt requirements:
- "Write your complete answer to `/app/answers/B.2.md`" -> I will provide the content.
- "Markdown (LaTeX or Unicode math is fine)" -> Used.
- "Give rigorous reasoning" -> Done.

Ready.
