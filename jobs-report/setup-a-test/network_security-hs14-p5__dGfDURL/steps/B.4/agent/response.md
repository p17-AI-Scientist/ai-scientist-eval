

The server's defense is based on a black-list approach that specifically filters for the equality operator `=`. This can be defeated because SQL provides multiple alternative operators for performing comparisons that do not utilize the equals sign.

An attacker can inject an equivalent logical expression using these alternative operators. The database parser will interpret these operators correctly just as it would `=`, but the server's static string filter will not detect them.

Common alternatives include:

1.  **The `LIKE` operator**:
    *   **Payload:** `' OR '1' LIKE '1`
    *   **Resulting Query:** `... WHERE password = '' OR '1' LIKE '1'--'`
    *   **Reasoning:** The `LIKE` operator checks for a pattern match. The string `'1'` matches the pattern `'1'`, so the condition evaluates to `TRUE`.

2.  **The `IN` operator**:
    *   **Payload:** `' OR '1' IN ('1')`
    *   **Resulting Query:** `... WHERE password = '' OR '1' IN ('1')--'`
    *   **Reasoning:** The `IN` operator checks if a value exists within a set. The value `'1'` is in the list `('1')`, so the condition evaluates to `TRUE`.

3.  **The `BETWEEN` operator**:
    *   **Payload:** `' OR '1' BETWEEN '0' AND '9'`
    *   **Resulting Query:** `... WHERE password = '' OR '1' BETWEEN '0' AND '9'--'`
    *   **Reasoning:** The `BETWEEN` operator checks if a value falls within a range. `'1'` falls between `'0'` and `'9'`, so the condition evaluates to `TRUE`.

4.  **Regular Expression Matching (e.g., MySQL `REGEXP`)**:
    *   **Payload:** `' OR '1' REGEXP '1`
    *   **Resulting Query:** `... WHERE password = '' OR '1' REGEXP '1'--'`
    *   **Reasoning:** The string `'1'` matches the regular expression `'1'`, evaluating to `TRUE`.

**Conclusion:**
By relying on a static check for a specific character (`=`), the application assumes that this is the only way to express equality in SQL. Since the application constructs the query by simple concatenation, any syntactically valid SQL operator introduced by the user becomes executable code. To prevent this, the application must use **parameterized queries**, which treat all user input as data rather than executable SQL commands, rendering such filters unnecessary.