# Answer B.2: Why the string `' OR '1' = '1` is a security risk (1 point)

**The string `' OR '1' = '1` allows an attacker to manipulate the logical structure of an SQL statement when the application concatenates raw user input into the query.**

### Step‑by‑step reasoning
1. **Typical vulnerable code**
   ```python
   # Example of insecure query construction
   sql = "SELECT * FROM users WHERE username='" + user_input + "'"
   ```
   The user‑supplied `user_input` is placed directly inside the single‑quoted literal that the query expects.

2. **What the attacker supplies**
   *User input*: `"' OR '1' = '1"`
   When inserted, the resulting SQL becomes:
   ```sql
   SELECT * FROM users WHERE username='' OR '1' = '1'
   ```
   Note the closing quote after the empty string (`''`) and the added `OR '1' = '1'` clause.

3. **Effect on query logic**
   - `'1' = '1'` is a *tautology* that always evaluates to true.
   - Because the `WHERE` clause now contains `... OR true`, the entire condition evaluates to true for **every row** in the `users` table.
   - Consequently, the query returns **all** user records instead of only the requested one, effectively bypassing authentication or exposing data.

4. **Why it is a security risk**
   - **Confidentiality breach**: The attacker can retrieve data they are not authorized to see.
   - **Authentication bypass**: In login forms, the same technique can make the password check always succeed, granting unauthorized access.
   - **Escalation possibilities**: Once inside, the attacker may chain further attacks (e.g., extracting more data, modifying records, or executing additional statements via stacked queries).
   - **Predictability**: The payload works regardless of the actual username because the tautology dominates the predicate.

5. **Root cause**
   - The application fails to *validate* or *sanitize* the input and does not use *parameterised queries* (prepared statements). Without separating data from code, user input becomes part of the query syntax and can alter its semantics.

### Summary
`' OR '1' = '1` is dangerous because, when inserted unchecked into an SQL statement, it closes the intended string literal, injects a logical `OR` that is always true, and thereby subverts the logic of the `WHERE` clause. Proper input handling (parameterisation, escaping, validation) eliminates this risk.
