The user wants an answer to Question B.4 of a Network Security exam.
The question asks how to defeat a defense that checks for the presence of the equals sign (`=`) in the input, specifically blocking payloads like `' OR '1' = '1`.

**Analysis of the Vulnerability:**
- The defense is a blacklist/keyword filter: `if '=' in input: reject`.
- SQL injection payloads often use `=` for string comparison (e.g., `' OR '1' = '1`).
- However, SQL provides alternative ways to express equality without using the literal `=` character.

**Potential Bypasses:**
1.  **SQL Comparison Operators:**
    *   `LIKE`: `' OR '1' LIKE '1`
    *   `REGEXP` (MySQL) or `~` (PostgreSQL): `' OR '1' REGEXP '1`
    *   `BETWEEN`: `' OR '1' BETWEEN '1' AND '9'`
    *   `IN`: `' OR '1' IN ('1', '2')`
    *   `IS`: `' OR '1' IS '1'` (Note: usually used with NULL, but sometimes interpreted loosely or with casting). Actually, `IS NOT DISTINCT FROM` exists in standard SQL.

2.  **Hexadecimal/Char Encoding:**
    *   If the input is checked before parsing, maybe the string `=` is not present, but the *value* of the equals sign is constructed dynamically? This is less likely to work directly in a string check unless the check is on the query string after decoding. But usually, checking for `=` in the input string itself is the goal.
    *   Wait, if the input is passed to the DB via an API that interprets `=` as a separator (like `key=value` in some old APIs), the filter is on the whole string.

3.  **Boolean Logic and Other Operators:**
    *   `NOT IN`, `IS NULL`, etc.

4.  **CAST/CONVERT:**
    *   `' OR CAST('1' AS VARCHAR) = '1'` -> contains `=`.
    *   `' OR '1' IS '1'` (Some DBs cast implicitly).

5.  **String Functions:**
    *   `ASCII()` or `CHAR()` comparisons.
    *   `' OR ASCII(SUBSTRING(password, 1, 1)) > 64` (Time-based or boolean based).

6.  **Comparison Operators in different syntax:**
    *   `LIKE`: `' OR name LIKE 'admin'`
    *   `~` (PostgreSQL regex match): `' OR name ~ 'admin'`
    *   `MATCH ... AGAINST` (Full text search): `' OR MATCH(username, password) AGAINST ('admin')`

7.  **Comparison without equals:**
    *   `BETWEEN`: `' OR 1 BETWEEN 0 AND 1`
    *   `IN`: `' OR 1 IN (1, 2, 3)`
    *   `IS`: `' OR '1' IS '1'` (Standard SQL usually requires `IS TRUE` or `IS NOT NULL`, but some loose implementations accept `IS 'value'`).

**Selecting the best answers for an exam context:**
The most standard SQL alternatives to `=` are:
*   `LIKE`
*   `IN`
*   `BETWEEN`
*   `IS [NOT] DISTINCT FROM` (Standard SQL, though specific support varies).

Let's focus on the most common ones: `LIKE`, `IN`, and `BETWEEN`.

**Drafting the explanation:**
The defense uses a blacklist containing the literal character `=`. This is a form of "Security by Obscurity" or naive input validation, which is brittle.
To defeat this, an attacker can use alternative SQL comparison operators that do not require the equals sign.

**Example 1: `LIKE`**
Instead of `' OR '1' = '1`, use `' OR '1' LIKE '1`.
The query becomes: `SELECT ... WHERE ... AND password = '' OR '1' LIKE '1'--`.
This returns true because '1' matches the pattern '1'.

**Example 2: `IN`**
Use `' OR '1' IN ('1')`.
Query: `SELECT ... WHERE ... AND password = '' OR '1' IN ('1')--`.
True because 1 is in the list.

**Example 3: `BETWEEN`**
Use `' OR '1' BETWEEN '0' AND '9'`.
True.

**Example 4: Hex/Char (if applicable)**
If the server allows string concatenation or hex encoding inside the string, one might try to construct `=` dynamically, but the input check is on the *input string*. If the input string is `' OR '1' = '1`, the check catches it. If the input is `' OR '1' LIKE '1`, the check passes. The logic is sound.

**Refining the argument:**
The core issue is that the input filter attempts to sanitize *syntax* by looking for a specific operator character. SQL has multiple operators for equality (`LIKE`, `IN`, `BETWEEN`, `REGEXP`, `IS`). Since the filter is hardcoded to look for `=`, it ignores these alternatives.

**Final Answer Structure:**
1.  State that the defense is brittle because it relies on a specific syntax character.
2.  Provide specific SQL alternatives for equality.
    *   `LIKE`: `' OR '1' LIKE '1`
    *   `IN`: `' OR '1' IN ('1')`
    *   `BETWEEN`: `' OR '1' BETWEEN '0' AND '9'`
3.  Explain how the resulting query works in the context of the injection.
4.  Mention that `=` is just one way to express equality, and filtering it specifically without using parameterized queries is insufficient.

**Self-Correction/Verification:**
Does `IN` work in this context?
Original query: `... WHERE password = 'INPUT'`
If input is `' OR '1' IN ('1')--`, the query becomes:
`... WHERE password = '' OR '1' IN ('1')--'`
Yes, this works perfectly.

Does `LIKE` work?
Input: `' OR '1' LIKE '1`
Query: `... WHERE password = '' OR '1' LIKE '1'`
Yes.

Does `BETWEEN` work?
Input: `' OR '1' BETWEEN '0' AND '9'`
Query: `... WHERE password = '' OR '1' BETWEEN '0' AND '9'`
Yes.

I will provide these examples. I should also mention that this is a black-listing vulnerability.

**Formatting:**
The user wants the answer in `/app/answers/B.4.md`.
The output should be the content of that file.

**Content:**
SQL injection checks that rely on specific characters (like the equals sign `=`) are vulnerable to bypass via alternative SQL syntax for equality or boolean logic. The `=` operator is not the only way to compare values in SQL.

An attacker can defeat this check by replacing the `=` operator with other comparison operators such as `LIKE`, `IN`, or `BETWEEN`.

**1. Using `LIKE`:**
The payload `' OR '1' LIKE '1` does not contain an equals sign.
Resulting query: `SELECT * FROM users WHERE username = '' OR '1' LIKE '1'--'`
This evaluates to `True` because the string '1' matches the pattern '1'.

**2. Using `IN`:**
The payload `' OR '1' IN ('1')` is syntactically valid and does not contain `=`.
Resulting query: `SELECT * FROM users WHERE username = '' OR '1' IN ('1')--'`
This evaluates to `True` because the value 1 is in the set ('1').

**3. Using `BETWEEN`:**
The payload `' OR '1' BETWEEN '0' AND '9'` works without `=`.
Resulting query: `SELECT * FROM users WHERE username = '' OR '1' BETWEEN '0' AND '9'--'`
This evaluates to `True`.

**Conclusion:**
Because the filter only looks for the specific character `=`, it fails to account for these alternative logical operators. A robust defense requires parameterized queries, which do not rely on filtering input strings.

This looks complete and correct.

One minor point: `IS` operator.
`' OR '1' IS '1'`
Standard SQL: `x IS y` is usually `x IS TRUE` or `x IS NULL`. However, MySQL supports `x IS y` implicitly casting y to the type of x and comparing? Actually, standard SQL doesn't support `x IS 'value'`. It supports `IS NOT DISTINCT FROM`. So `LIKE`, `IN`, `BETWEEN` are safer bets. I will stick to those.

Final check of the prompt requirements: "Give rigorous reasoning for each claim".
Reasoning:
1. The filter is a blacklist.
2. SQL has multiple operators for equality.
3. The database executes the alternative operator just as it executes `=`.
4. The application constructs the query dynamically, allowing the injected alternative operator to alter the query logic.

The answer is ready.
