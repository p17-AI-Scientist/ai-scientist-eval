The user wants an answer to Question B.3.
The question describes a specific defense: the web service checks for the substring `' OR '` (with spaces) and rejects inputs containing it.
The goal is to explain how to defeat this defense in the context of SQL injection.

**Analysis:**
1.  **Current Defense:** `if "' OR '" in input: reject`
2.  **Attack Goal:** Inject SQL logic to bypass authentication or extract data.
3.  **Problem with Defense:** It's a blacklist approach. Blacklists are brittle because there are often multiple ways to express the same logic in SQL without using the exact forbidden substring.
4.  **SQL Specifics:**
    *   Whitespace handling: SQL is generally whitespace-insensitive regarding keywords. `'OR'` is the same as `' OR '`. `'OR'` is the same as `'OR'` (if quoted) or `OR` (unquoted).
    *   Case sensitivity: `'or'` vs `' OR '`.
    *   Alternative operators: `AND 1=1` (maybe the logic is OR, but what if the SQL structure is `WHERE col = X AND pass = Y`? An injection like `' OR 1=1` changes the logic. If the app checks `if "' OR '" in input`, maybe it missed `' or '`.
    *   Comments: `/**/` to separate keywords if necessary, though `'OR'` is usually fine.
    *   Encoding: URL encoding, Unicode encoding.

**Strategy to defeat `' OR '` check:**
1.  **Case Insensitivity:** SQL keywords are case-insensitive. Use `' or '` instead of `' OR '`. If the check is `input.find("' OR '")`, it won't catch lowercase. Even if it's `input.lower().find("' or '".lower())`, it might be vulnerable to encoding.
2.  **Whitespace Removal/Compression:** SQL ignores extra whitespace. `'OR'` (no spaces) might bypass a check that looks for the specific spacing. E.g., `'OR'` is syntactically valid in many contexts if quoted. Even `OR` without quotes might be parsed correctly depending on the surrounding SQL.
    *   Payload: `'or '1'='1` (if the original check is case sensitive).
    *   Payload: `'OR'1'='1` (if the check requires spaces around OR).
3.  **Comments to break up the pattern:** If the check looks for `' OR '`, maybe `'/**/OR/**/'` bypasses it if the scanner doesn't handle comments, though usually `'OR'` is enough.
4.  **Alternative SQL Logic:**
    *   Instead of `OR`, use logic that implies truth or bypasses.
    *   If the SQL is `WHERE user = 'x' AND pass = 'y'`, we want to make it true.
    *   `' OR 1=1 --` works.
    *   `' or 1=1 --` works.
    *   `' OR '1'='1` works.
    *   What if the check is strict?
    *   Payload: `' or '1' = '1` (lowercase).
    *   Payload: `'OR'1'='1` (remove spaces around OR).

**Most robust answer:**
Focus on **whitespace insensitivity** and **case insensitivity** in SQL parsers vs. naive string matching in application code.

**Example Payloads:**
1.  `' or '1' = '1` (Case change).
2.  `'OR'1'='1` (Remove spaces around OR). SQL parsers generally treat `OR` as a keyword regardless of surrounding whitespace if the context allows. Specifically, inside a quote, it's a string `'OR'`. But wait, the injection usually breaks out of the quote.
    *   Original SQL: `SELECT * FROM users WHERE name = 'input'`
    *   Input: `' OR 1=1` -> `SELECT * FROM users WHERE name = '' OR 1=1`
    *   Input: `'OR'1'='1` -> `SELECT * FROM users WHERE name = ''OR'1'='1` -> Syntax error? No.
    *   Let's look at the input `' OR '1' = '1`.
    *   Input: `' OR 1 = 1`
    *   Input: `' or 1 = 1`
    *   Input: `'/**/OR/**/1/**/=/**/1`

**Refining the "Spaces" aspect:**
The prompt specifies the check is for `' OR '` (with spaces).
If the user provides `' OR 1=1 --`, it contains `' OR `.
If the user provides `'or 1=1 --`, it does *not* contain `' OR '` (assuming case-sensitive check).
If the user provides `'OR'1'='1` (no spaces around OR), does it work?
SQL: `WHERE name = ''OR'1'='1` -> This might be interpreted as string concatenation in some DBs or a syntax error.
However, `OR` is a keyword.
If the SQL is `WHERE name = 'input'`, and input is `' OR 1=1`.
Result: `WHERE name = '' OR 1=1`.
If input is `'or 1=1`. Result: `WHERE name = ''or 1=1` (valid syntax in SQL).

**Conclusion:**
The defense is a **static string match** (blacklist). It fails because:
1.  **Case Sensitivity:** SQL keywords are case-insensitive (`or` vs `OR`).
2.  **Whitespace Handling:** SQL ignores extra whitespace. The substring check might miss variations like `'OR'` or `' or '`.
3.  **Encoding:** URL encoding or Unicode escaping can hide the pattern from the simple string check.

I will structure the answer around these points.

**Drafting the response:**
1.  **Vulnerability of Blacklist/Whitelist:** The defense relies on string matching (blacklisting), which is inherently brittle compared to parameterized queries.
2.  **SQL Whitespace Insensitivity:** SQL parsers ignore whitespace. The payload `'or '1' = '1` (lowercase) or `'OR'1'='1` (no spaces) achieves the same logical outcome.
3.  **Case Insensitivity:** SQL keywords are case-insensitive. Using `' or '` instead of `' OR '` bypasses a case-sensitive check.
4.  **Alternative Encodings:** URL encoding (`%27%20OR%20`) might bypass the check if the server decodes it *after* the check or if the check only applies to the raw string before decoding.

**Specific focus on the prompt's constraint:**
The check is specifically for `' OR '` (with spaces).
To defeat `' OR '`:
*   Use `' or '` (case change).
*   Use `'OR'` (remove spaces).
*   Use `'/**/OR/**/'` (comment injection).

I will formulate the final answer clearly.

**Structure:**
1.  **Core Concept:** Blacklist vulnerability.
2.  **Case Insensitivity:** SQL is case-insensitive.
3.  **Whitespace Insensitivity:** SQL allows variable whitespace.
4.  **Payload Examples:** Show how the check fails against these variations.

**Constraint Check:**
The prompt asks to write the answer to `/app/answers/B.3.md`.
The prompt asks for rigorous reasoning.

**Final Polish:**
The server's defense is a **blacklist filter** (specifically a substring check). Such defenses are defeated because SQL is context-aware and allows syntactic variations that achieve the same result without matching the forbidden literal string.
1.  **Case Insensitivity:** SQL keywords are case-insensitive. Changing `' OR '` to `' or '` bypasses a case-sensitive check.
2.  **Whitespace Insensitivity:** SQL parsers are tolerant of whitespace. Changing `' OR '` to `'OR'` (no spaces) or `' or '` bypasses checks relying on specific spacing.
3.  **Encoding:** URL encoding can mask the payload (e.g., `%27%20OR%20`).

I will focus on the first two as they are the most direct "code" bypasses.

One specific detail: The prompt says the check is for `' OR '` (OR with a space on either side).
Input: `' OR '1' = '1`
Payload: `'or '1' = '1` -> matches `'or '` but not `' OR '`.
Payload: `'OR'1'='1` -> matches `'OR'` but not `' OR '`.

I will write the answer now.
