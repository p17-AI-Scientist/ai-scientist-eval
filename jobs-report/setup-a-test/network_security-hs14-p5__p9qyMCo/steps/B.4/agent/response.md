

The server's defense can be defeated by using a different logical operator that creates a **tautology** (an expression that is always true) without using the equals sign.

**Example Payload:**
`' OR 1 < 2`

**Rigorous Reasoning:**
1.  **Alternative Logic**: The defense specifically targets the equality operator (`=`). However, other operators like less-than (`<`) or greater-than (`>`) can serve the same logical purpose.
2.  **Tautology**: The expression `1 < 2` is logically true.
3.  **Query Execution**: Assuming the vulnerable SQL query is `SELECT * FROM Users WHERE username = 'USER_INPUT'`, substituting the payload results in:
    ```sql
    SELECT * FROM Users WHERE username = '' OR 1 < 2 ...
    ```
4.  **Evaluation**: The SQL engine evaluates the `WHERE` clause. The condition `1 < 2` evaluates to `TRUE`.
5.  **Result**: Because the `OR` operator requires only one side of the condition to be true, the entire clause evaluates to `TRUE` for every record in the database. This causes the server to return all data or grant access, successfully bypassing the check.

Other valid bypasses include using `LIKE` (e.g., `' OR 1 LIKE 1`) or `IS NOT NULL` (e.g., `' OR 1 IS NOT NULL`), as these also avoid the `=` character while ensuring the query always returns results.