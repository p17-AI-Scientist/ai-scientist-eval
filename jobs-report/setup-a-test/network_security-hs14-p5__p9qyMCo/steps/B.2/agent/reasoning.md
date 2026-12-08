The user wants me to answer Question B.2 about SQL injection.
The question asks: "Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?"
The format requires writing the answer to `/app/answers/B.2.md` in Markdown.
The tone should be a rigorous, written exam response.

Input string: `' OR '1' = '1`
Context: SQL injection.
Mechanism:
Normally, input is placed inside quotes in an SQL query, e.g., `SELECT * FROM users WHERE username = 'INPUT'`.
If INPUT is `' OR '1' = '1`, the resulting query becomes:
`SELECT * FROM users WHERE username = '' OR '1' = '1'`
The `'` closes the first string.
The `OR '1' = '1'` is a condition that is always true.
Since `OR` combines conditions, if either is true, the whole condition is true.
The empty string `''` might not match anything (depending on the DB), but `'1' = '1'` is universally true.
Therefore, the `WHERE` clause evaluates to TRUE for every row in the table.
This causes the query to return all rows from the table, bypassing authentication or authorization checks.

Let's structure the answer:
1. Explain the context of how user input is typically embedded into SQL queries (string concatenation within quotes).
2. Show the resulting SQL query when the malicious string is injected.
3. Analyze the resulting query: the first quote terminates the initial string literal, and the injected payload adds a new condition (`OR '1' = '1'`).
4. Explain the logic of the `OR` operator: `'1' = '1'` is a tautology (always true).
5. Conclude the effect: the `WHERE` clause becomes permanently true, causing the query to return all records, thereby bypassing authentication or data access controls.

Drafting the response:
The string `' OR '1' = '1` is a classic example of a logic manipulation payload in SQL injection. Its danger stems from how user input is typically concatenated into SQL query strings.

In a typical vulnerable application, a query might look like this:
`SELECT * FROM Users WHERE username = 'USER_INPUT'`

If an attacker provides `' OR '1' = '1` as the `USER_INPUT`, the resulting SQL statement becomes:
`SELECT * FROM Users WHERE username = '' OR '1' = '1'`

Here is the rigorous breakdown of why this compromises security:
1. **String Termination**: The leading single quote (`'`) in the payload closes the original string literal intended for the `username` field. This leaves the SQL parser "floating" inside the query structure, allowing the attacker to append new SQL syntax.
2. **Logic Alteration**: The appended payload `OR '1' = '1'` introduces a new logical condition. In SQL, the `OR` operator returns true if at least one of its operands is true.
3. **Tautology**: The expression `'1' = '1'` is a tautology; it evaluates to true for every record in the database because the string literal "1" is always equal to itself.
4. **Result**: Consequently, the entire `WHERE` clause evaluates to `TRUE` for every row in the table. Instead of filtering for a specific user, the query returns all records. This effectively bypasses authentication checks (allowing login as any user without a password) or exposes the entire database content to the attacker.

This looks solid. I will format it nicely in Markdown.

Double check the input string provided in the prompt: `' OR '1' = '1`
Yes, that matches the standard example.

Final check of the prompt requirements: "Give rigorous reasoning for each claim".
The reasoning covers syntax modification, logical operators, and evaluation results.

I will write the final output now.
