

The server's defense can be defeated by using **alternative SQL comparison operators** or **logical constructs** that evaluate to true without using the equals sign (`=`).

**Rigorous Reasoning:**

1.  **Operator Substitution (`LIKE`):**  
    The `LIKE` operator is used in SQL for pattern matching and can be used to verify equality.
    *   *Original Payload:* `' OR 'a' = 'a`
    *   *New Payload:* `' OR 'a' LIKE 'a`
    *   *Analysis:* The substring `'` appears, triggering the initial check, but the specific sequence `= ` is replaced by `LIKE `. The database evaluates `'a' LIKE 'a'` as `TRUE`. This effectively bypasses the authentication logic while evading the string filter.

2.  **Set Membership (`IN`):**  
    The `IN` operator checks if a value matches a value within a list of values.
    *   *New Payload:* `' OR 'a' IN ('a')`
    *   *Analysis:* This statement asserts that `'a'` is a member of the set `('a')`. This evaluates to `TRUE` without using the `=` character.

3.  **Comparison Operators (`>`, `<`, `<>`):**  
    Logical comparisons can be established using inequality operators to form tautologies.
    *   *New Payload:* `' OR 'a' > 'z'` (if the intent is false, swap to `<` or `>=`).
    *   *Analysis:* For a bypass, one would use `' OR 'a' >= 'a'`, which evaluates to `TRUE`.

**Conclusion:**  
The defense is defeated because it relies on a **static string filter** (blacklist) rather than semantic analysis of the SQL query. Since SQL provides multiple syntactic alternatives for equality and logical checks, blocking a single operator is insufficient. A robust defense requires **parameterized queries**, which separate code from data, rendering the specific characters used for comparison irrelevant to the query's execution plan.