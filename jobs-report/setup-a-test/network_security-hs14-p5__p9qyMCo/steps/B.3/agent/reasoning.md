The user wants an answer to Question B.3 of a Network Security exam.
The question asks how to defeat a specific defense mechanism against SQL Injection.
The defense is: checking for the substring `' OR '` (case-sensitive, with spaces) in the input and rejecting it.

I need to explain how an attacker can bypass this check while still achieving the goal of a SQL injection attack (evaluating a tautology).

The goal of the attack is to make a query evaluate to true.
Original payload: `' OR '1' = '1`
Defense: Blocks `' OR '` (quote space OR space quote).

How to bypass?
1.  Case insensitivity: SQL keywords are case-insensitive. `or` instead of `OR`.
2.  Whitespace variation: SQL ignores extra whitespace. `O R` or just `OR` without surrounding spaces if the syntax allows, though `' OR '` usually implies the specific pattern in a string context.
3.  Comment syntax: Using comments to bypass the rest of the query, but here the goal is just the `OR` logic.
4.  Hex/Unicode encoding: If the web server decodes the payload *after* checking, or if the database client/DB allows non-standard encoding. But usually, the check is done in the application code on the raw string.
5.  Different tautology: Instead of `'1'='1`, use `'a'='a`? No, the defense is on the keyword, not the equality.
6.  Alternative syntax for logic:
    *   `AND 1=1`? No, usually authentication checks `username` and `password`. If it's `WHERE username = '' AND 1=1`, that's valid. But the defense blocks `' OR '`. What about `' AND '1' = '1`? That doesn't help bypass a password check unless we target the username field directly.
    *   If the target is login: `SELECT * FROM users WHERE user = 'input' AND pass = 'input'`.
    *   Payload: `' OR 1=1 --`. The defense blocks `' OR '`.
    *   Payload: `' OR 1=1 --` does NOT contain `' OR '` (quote space OR space quote).
    *   Wait, the original blocked payload was `' OR '1' = '1`.
    *   The check is specifically for the substring `' OR '`.
    *   If the payload is `' OR 1=1`, does it contain `' OR '`?
        *   Yes, if it's `' OR 1`. The pattern is `'` space `O R` space `'`.
        *   Wait, the text says `substring ' OR '`.
        *   Payload: `' OR '1' = '1`. This contains `' OR '`.
        *   Payload: `' OR 1 = 1 --`. This contains `' O R ` but not `' OR ' ` (quote space OR space quote). Wait, if the user puts `' OR 1`, there is no closing quote before 1.
        *   Let's look at the check string: `' OR '`.
        *   If the payload is `' OR 1=1 --`, the substring is `' O R 1`. The defense might miss it if it strictly looks for `' OR '` (quote-space-OR-space-quote).
        *   However, usually, these regex/substring checks in exams are meant to be bypassed by **Case Insensitivity** or **Whitespace manipulation**.

Let's assume the defense is a literal string check.
Defense: `if "' OR '" in user_input: reject`.

Payload: `' or '1'='1`
Does it contain `' OR '`?
No. It contains `' or '`.
SQL is case-insensitive. `SELECT ... WHERE ... ' or '1'='1` works exactly like `OR`.

Another possibility: Whitespace.
Defense: `' OR '`
Payload: `'OR'`? No, SQL needs space usually. `' OR '1'='1`.
If the defense is regex `/\x27\s+OR\s+\x27/i`, then maybe not.
But if the defense is simply substring check for `' OR '`, then changing case to `' or '` defeats it.

Another approach: Comment the closing quote?
If the check is `' OR '`, maybe the attacker can omit the closing quote?
Payload: `' OR 1=1 --`
Does this contain `' OR '`?
It contains `' O R ` (space O R space). It does NOT contain `' OR '` (space O R space QUOTE).
Unless the payload is `' OR '1' = '1`.
If the payload is `' OR 1=1 --`, the server might reject it if it checks for `' OR `, but the prompt specifically says `' OR '` (with quotes).
Actually, if the defense is `if "' OR '" in s`, then `' OR 1=1` is safe.
But wait, if the original query is `WHERE user = 'INPUT'`, and input is `' OR 1=1 --`, the query becomes `WHERE user = '' OR 1=1 --'`. This works.

However, the most standard "textbook" answer for bypassing a substring check on keywords like OR/AND is **Case Insensitivity**.
The string `' OR '` is uppercase. SQL handles `or` exactly the same.
So the payload `' or '1'='1` contains `' or '`, not `' OR '`.

Another standard bypass is **Whitespace**.
`'   OR   '` contains `'   OR   '`, not `' OR '`.

Another bypass: **Hex encoding** (if the language handles it, e.g., PHP magic quotes or old MySQL settings, though less likely in modern generic context).

Let's look at the phrasing: "checks for the occurrence of the substring ' OR ' (OR with a space on either side)".
It explicitly defines the string to check.
If the input is `' or '1'='1`, it contains `' or '`, not `' OR '`.
So Case Insensitivity is the strongest answer.

Also, consider the logic of the injection.
If the defense is meant to stop the specific pattern `' OR '1' = '1`, the attacker can change the tautology part?
No, the question asks how to defeat the *defense* (the check), implying we still want the injection to work.
The check blocks `' OR '`.
If I use `' OR '1' = '1`, it is blocked.
If I use `' or '1' = '1`, it is NOT blocked (case mismatch) and SQL interprets `or` as logical OR.
Thus, authentication is bypassed.

Another option:
Use `UNION SELECT`?
`' UNION SELECT 1,2,3 --`
Does this contain `' OR '`? No.
This is also a valid attack vector that doesn't use `OR` at all, assuming the check is specific to `' OR '`.
But usually, these questions look for the specific property of the keyword itself (case, whitespace).
Using `UNION` is a "different attack", whereas bypassing the `OR` check shows understanding of SQL parsing.
However, `UNION` is often blocked by WAFs too.
The case-insensitivity argument is the most direct rebuttal to a string check.

Let's formulate the answer.
1.  **Case Insensitivity**: SQL keywords like `OR` are case-insensitive. The defense checks for uppercase `' OR '`. By using lowercase `' or '`, the substring check fails to detect the malicious pattern, but the database still interprets it correctly.
2.  **Whitespace**: SQL ignores whitespace. The defense checks for single spaces. Using multiple spaces (e.g., `'   OR   '`) or newlines might bypass a rigid substring check.

I will focus on Case Insensitivity as the primary rigorous reason, and mention whitespace as secondary.

Wait, is there a nuance?
Defense: `if "' OR '" in input:`
Payload: `' OR '1' = '1` -> Blocked.
Payload: `' or '1' = '1` -> Passes check, works in DB.

Is there any other interpretation?
Maybe the defense allows `'OR'`?
If the defense is literally checking for the string `' OR '`, then `'OR'` (no spaces) might not be caught?
`SELECT * FROM Users WHERE name = ''OR'1'='1` -> Syntax error (missing space).
But `SELECT * FROM Users WHERE name = '' OR '1'='1` -> Valid.
If the defense checks `' OR '`, it requires spaces.
So `'OR'` might work if the SQL parser is lenient, but SQL usually requires whitespace between keywords and values if they run together? No, `1OR1` is syntax error. `1 OR 1` is valid.
So spaces are needed.

Conclusion: Case insensitivity is the best answer.

Answer structure:
The defense can be defeated by exploiting the **case-insensitivity** of SQL keywords. The database engine interprets `or`, `Or`, and `OR` identically. Therefore, substituting the uppercase `OR` with the lowercase `or` in the payload (e.g., `' or '1' = '1`) avoids matching the specific substring `' OR '` required by the defense mechanism, while still successfully constructing a logical tautology that bypasses authentication.

Alternatively, one could exploit the handling of **whitespace**. The defense looks for a specific spacing pattern. By using excessive whitespace (e.g., `'   OR   '1'='1`) or comment syntax (e.g., `'/**/OR/**/'`), the attacker can obscure the pattern from a naive string search while maintaining valid SQL syntax.

I will provide the Case Insensitivity argument as the primary one.

One more check: Does the prompt imply the defense is checking for `' OR '` strictly?
"checks for the occurrence of the substring ' OR ' (OR with a space on either side)"
Yes.
So `' or '` does not match.

Final Answer Plan:
State that SQL keywords are case-insensitive.
Explain that `' or '` is functionally identical to `' OR '` in SQL.
Explain that `' or '` does not contain the substring `' OR '` (assuming case-sensitive substring search, which is standard for string functions like `in` or `indexOf` unless specified otherwise).
Therefore, the check is bypassed.

Also, mentioning `UNION` based injection is a valid "defeat" of the defense because it doesn't use `OR` at all, but usually, in the context of "bypassing the OR check", they want the OR payload modified. I'll stick to the case-insensitivity.

Wait, looking at the previous question B.2, the payload was `' OR '1' = '1`.
If I just change case: `' or '1' = '1`.
This works.

I will write the answer now.

One detail: The prompt says "checks for the occurrence of the substring ' OR '".
It does not say "regex".
So exact string match.
Case sensitivity is the key.

Answer:
The server's defense can be defeated by exploiting the **case-insensitivity** of SQL keywords. SQL interprets keywords such as `OR`, `or`, and `Or` identically. Consequently, an attacker can modify the payload to use lowercase letters, such as `' or '1' = '1`, which satisfies the logic of the injection but fails to match the specific uppercase substring `' OR '` required by the defense mechanism. Additionally, attackers could manipulate **whitespace** (e.g., using extra spaces or tabs) or comment syntax (e.g., `/ ** / OR / ** /`) to further obfuscate the pattern if the check is rigid.

I'll refine this to be very rigorous.

1.  **Case Insensitivity**: SQL parsers treat keywords regardless of case.
2.  **Substring Match**: A naive substring search (e.g., `indexOf` or `in`) is typically case-sensitive.
3.  **Bypass**: Lowercase `or` bypasses the check.

I will write this out.
