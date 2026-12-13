The user wants me to answer Question B.4 from a university "Network Security" exam.
The question asks: "Now suppose the web service checks for the equals sign in the input, so `' OR '1' = '1` and `' OR 'a' = 'a` are both detected. How can this check be defeated?"

Analysis:
The previous defenses were simple string matching (blacklisting).
The new defense checks for the equals sign `=`.
SQL Injection payloads often rely on comparison operators.
If `=` is blocked, attackers can use alternative comparison operators in SQL.
Common alternatives: `LIKE`, `IN`, `BETWEEN`, `>`, `<`, `>=`, `<=`, `!=`, `<>`.
For tautologies (always true conditions):
`' OR 1=1` -> `' OR 1<>0` or `' OR 1>0` or `' OR 1 IN (1)` or `' OR ''=''` (if `=` is the only block, this might fail, but `LIKE` works).
Actually, `LIKE` is a very common alternative. `' OR 'a' LIKE 'a`.
Also `IN`: `' OR '1' IN ('1')`.
Also logical inequality: `' OR '1' <> '1'` (false, but if we want true, `' OR '1' > '0'`).

Let's look at the specific context. The previous example was `' OR '1' = '1`.
If `=` is blocked, how do we make a tautology or bypass logic?
1.  **Use `LIKE`**: `' OR 'a' LIKE 'a`. This evaluates to true. It doesn't use `=`.
2.  **Use `IN`**: `' OR '1' IN ('1')`. Evaluates to true.
3.  **Use `>` or `<`**: `' OR '1' > '0'`. Evaluates to true.
4.  **Use `!=` or `<>`**: Note: `<>` is the SQL standard for "not equal". If we use `<>` in a tautology context, we need to be careful. `' OR 1 <> 0` is true.

The most robust answer usually highlights that `=` is just one of many comparison operators. SQL supports logical equivalence through other means.

Structure of the answer:
1.  Identify the weakness: The defense is a partial blacklist. It blocks one operator but not others.
2.  Propose a specific counter-payload: Use `LIKE`, `IN`, or other comparison operators.
3.  Explain why it works: SQL parsers recognize these operators as valid comparisons.
4.  Provide an example payload.

Example payload: `' OR 'a' LIKE 'a`.
Or: `' OR 1 IN (1)`.

Let's refine the reasoning.
The server checks for `=`.
Payload: `' OR '1' LIKE '1'`.
This bypasses the check because `=` is not present.
Result: The database evaluates `'1' LIKE '1'` as TRUE.
The query logic is still modified.

Another angle: `!=`.
If the goal is to bypass authentication: `SELECT * FROM users WHERE username = '' OR 1<>0 AND ...`
Wait, `<>` is often used for not-equal. `1<>0` is true.
But `LIKE` is very distinct.

Let's stick to the simplest explanation: SQL supports multiple comparison operators. Blocking `=` leaves `LIKE`, `IN`, `>`, `<`, etc., available.

Drafting the response:
The check can be defeated by substituting the equals sign (`=`) with alternative SQL comparison operators that achieve the same logical result.

1.  **Alternative Comparison Operators:** SQL defines several operators for equality and comparison, such as `LIKE`, `IN`, `BETWEEN`, and inequality operators like `>` or `<>`.
2.  **Payload Modification:** Instead of `' OR '1' = '1`, the attacker can use a payload like `' OR '1' LIKE '1`.
3.  **Logical Equivalence:** The string `'1'` matches the pattern `'1'` using the `LIKE` operator just as it does with `=`. The database evaluates this condition as true, effectively bypassing the logic check.
4.  **Other Options:** Other valid payloads include `' OR 'a' IN ('a')` or `' OR '1' > '0'`.

Conclusion: The defense fails because it is a heuristic blacklist rather than a semantic analysis of the SQL query. Any comparison operator can be swapped to bypass a specific block.

Let's check the constraints. "Rigorous reasoning", "Markdown".

Refined Answer:
The defense can be defeated by using **alternative SQL comparison operators** or **logical constructs** that do not rely on the equals sign (`=`).

1.  **Operator Substitution:** The defense checks for a specific character (`=`), but SQL supports multiple ways to evaluate logical truth. For example, the `LIKE` operator is used for pattern matching and can verify equality.
    *   *Payload:* `' OR 'a' LIKE 'a`
    *   *Analysis:* The string `'a'` matches the pattern `'a'`. The database evaluates this as `TRUE`, achieving the same logical bypass as `' OR 'a' = 'a'`.

2.  **Set Membership (`IN`):** The `IN` operator checks if a value matches any value in a list.
    *   *Payload:* `' OR '1' IN ('1')`
    *   *Analysis:* The value `'1'` is present in the list `('1')`. This evaluates to `TRUE` without using `=`.

3.  **Range or Inequality:** Comparison operators like `>` or `<` can also form tautologies.
    *   *Payload:* `' OR '1' > '0'`
    *   *Analysis:* `'1'` is lexicographically greater than `'0'`, resulting in `TRUE`.

**Conclusion:**
The check is defeated because it relies on a **static string filter** rather than parsing the SQL logic. Since SQL allows multiple syntactic paths to achieve logical equivalence (equality testing), blocking a single operator is insufficient. A robust defense would require parameterized queries, which treat user input as data regardless of special characters or operators.

This looks solid.

One small detail: The prompt asks "How can this check be defeated?".
I will focus on the substitution of `=` with `LIKE` or `IN`.

Final Polish:
Start with the direct answer: Use alternative operators like `LIKE` or `IN`.
Explain the mechanism: The input is still injected, the logic is still altered, just via a different syntax path.
Give the example.
Conclude on the weakness of the approach.

Double check: Is there any trick?
Maybe `!=`?
If the original query is `WHERE pass = 'input'`, and we inject `' OR 'a' = 'a`, we get `WHERE pass = '' OR 'a' = 'a`.
If we use `' OR 'a' LIKE 'a`, we get `WHERE pass = '' OR 'a' LIKE 'a`. This works.

What if the input is used in a numeric context?
`WHERE id = 123`.
Input: `1 OR 1=1`.
Defense: Check for `=`.
Payload: `1 OR 1<>0`.
This works too.

The answer should be general but specific enough to be clear. `LIKE` is the most standard counter to equality checks in string contexts.

Let's write it out.
