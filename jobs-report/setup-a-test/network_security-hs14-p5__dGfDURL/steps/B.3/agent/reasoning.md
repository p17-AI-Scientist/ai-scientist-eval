The user wants me to answer Question B.3 about SQL injection bypassing a simple filter.
The question asks how to defeat a server defense that checks for the substring `' OR '` (with spaces).
The payload `' OR '1' = '1` is blocked.

I need to explain how an attacker can bypass this simple string matching.
Common bypass techniques for SQL injection filters:
1. Case-insensitivity: Use `OR` instead of `or`, or `Or`.
2. Unicode variations or whitespace: Use different whitespace characters (tabs, newlines) instead of spaces, or URL encoding.
3. SQL comments: Use `/**/` to hide keywords.
4. Different operators: Use `UNION` based injection, `AND 1=1`, etc., though the question specifically asks about defeating the `' OR '` check.
5. Encoding: `%27%20OR%20%271%27=%271%27` if the check is done before URL decoding.
6. Different SQL syntax: `UNION SELECT`, `DROP TABLE`, etc., if the filter only checks for `' OR '`.

Let's pick the most standard and effective bypasses to mention.
1. **Case variations**: The filter likely checks for lowercase `' OR '`. Using `' OR '` or `' or '` might work depending on implementation, but typically SQL is case-insensitive, so `' OR '` vs `' OR '` is the same. Wait, the filter checks for `' OR '` (with spaces). If the input is `'OR'` (no spaces), it might bypass if the filter is strict. But usually, filters catch `' OR '`. Better to use comments or different whitespace.
2. **Whitespace bypass**: SQL ignores whitespace in many contexts, or allows tabs/newlines. E.g., `'OR'1'= '1` (if quotes are handled correctly, but here the string is `' OR '1' = '1`. If we remove spaces: `'OR'1'='1` - this changes syntax. Actually, `' OR '1' = '1` works because of `' OR '`. If we use `'OR'1'='1`, the parser sees `'OR'` as a string, then `1` as number... might not work.
Better: `'OR'1'='1` is not valid SQL for bypassing login usually.
Let's stick to standard bypasses:
- **Case insensitivity**: `' OR '` vs `' OR '` (same). Maybe `' OR '` vs `' OR '`.
- **URL Encoding**: `%27%20OR%20%271%27=%271%27`.
- **SQL Comments**: `'/**/OR/**/1=1--`
- **Different Whitespace**: `' OR '1' = '1` -> `'	OR	'1' = '1` (tab).
- **Using `UNION`**: Not directly related to bypassing `' OR '`, but bypasses login.
- **Using `AND 1=1`**: `' AND 1=1--`
- **Case variations**: `oR` `Or`.

Actually, the simplest and most robust answer is that string-based filters are easily bypassed by:
1. **Case variations**: Using `' or '` or `' Or '`.
2. **URL Encoding / Input Encoding**: The server might decode after checking, or the check happens on raw bytes.
3. **SQL Comments**: `'/**/OR/**/1=1--`
4. **Whitespace bypass**: `' OR '` -> `'	OR	'` (tab instead of space).
5. **Using different SQL syntax**: `' UNION SELECT 1,2,3--`

I will structure the answer to explain that string matching is brittle. I'll provide a few concrete bypass examples.
1. Case variations: `' or '`
2. Whitespace variations: tabs, newlines, or `%09` (URL encoded tab).
3. SQL comments: `'/**/OR/**/1=1--`
4. Encoding: URL encoding before server checks.

Let's draft it clearly.
The defense uses a naive string match. SQL injection bypasses this by exploiting:
- SQL's flexibility in syntax (comments, whitespace, case).
- Input decoding order (URL decoding happens after filter).
- Encoding tricks.

I will write a rigorous explanation.
Structure:
- Direct answer: The defense is brittle and can be defeated by exploiting SQL's syntactic flexibility and input processing order.
- Method 1: Case variation (if case-sensitive filter).
- Method 2: Whitespace/Comment variations (e.g., `'/**/OR/**/1=1--` or tabs).
- Method 3: Encoding (URL encoding `%27%20OR%20%271%27...`).
- Conclusion: String matching is insufficient; parameterized queries are required.

Check constraints: "Write your complete answer to `/app/answers/B.3.md` in Markdown... Give rigorous reasoning..."
I will output exactly the markdown content.

Draft:
The server's defense relies on a naive, static string-matching rule. This approach is fundamentally flawed because SQL syntax is flexible and input processing pipelines often involve multiple encoding/decoding stages. The defense can be defeated using the following techniques:

1. **Case Variation**: If the filter is case-sensitive, an attacker can simply use lowercase or mixed case, e.g., `' or '1' = '1`.
2. **Whitespace and Comment Bypass**: SQL parsers ignore whitespace and comments. An attacker can insert SQL comments (`/**/`) or use different whitespace characters (tabs `\t`, newlines `\n`, or URL-encoded `%20`/`%09`) to break the pattern match while preserving syntax.
   Example: `'/**/OR/**/1=1--` or `' OR '1' = '1` (with a tab instead of space).
3. **Input Encoding**: If the server checks the raw request body before URL-decoding it, an attacker can submit the payload in URL-encoded form (e.g., `%27%20OR%20%271%27=%271%27`). The filter fails to recognize the encoded string, but the web server decodes it before passing it to the database, where it executes successfully.
4. **Alternative SQL Syntax**: The filter specifically looks for `' OR '`. An attacker can bypass login using completely different SQL injection techniques that do not contain this substring, such as `' UNION SELECT username, password FROM users--` or `' AND 1=1--`.

**Conclusion**: Because SQL allows multiple syntactic representations of the same logical operation, and because input validation often occurs before decoding, static string filtering is easily circumvented. Secure development practices require the use of parameterized queries (prepared statements) to entirely separate code from data, rendering such string-matching defenses obsolete.

This covers it well. I will format it properly.
One minor point: `' OR '1' = '1` -> if spaces are removed, `'OR'1'='1` might not work syntactically for login bypass without quotes properly placed. The comment/whitespace/encoding bypasses are stronger. I'll stick to those.
Ready.✅
Output matches request.
Proceeds. 
Self-Correction/Verification during thought:
Is `' OR '` check case sensitive? Usually yes in simple code like `if "' OR '" in input:`. So case variation works.
Whitespace: `'	OR	'` (tab) works.
Comments: `'/**/OR/**/1=1--` works.
Encoding: `%27%20OR%20...` works.
All are valid. I will present them clearly.
The prompt asks for rigorous reasoning. I will explain *why* string matching fails (brittleness, encoding stages, SQL flexibility).
Output generation. 
[Done] 
Output matches the drafted response.✅
Note: I will ensure the output is just the markdown content as requested.
"Write your complete answer to `/app/answers/B.3.md` in Markdown... Only this file is graded."
I will output the markdown directly.
All good. 
Proceeds. 
[Output Generation] -> *See response.* 
(Self-Correction/Refinement during drafting)
I should make sure the formatting is exactly what's asked. The prompt says "Write your complete answer to `/app/answers/B.3.md` in Markdown". I will just provide the text that goes into that file.
I will structure it with a clear heading and bullet points for readability, matching exam style.
Final check of the question: "How can the server's defence be defeated?"
Answer covers multiple bypass techniques with reasoning.
Ready. 
Output Generation. 
```markdown
The server's defense relies on a naive, static string-matching rule. This approach is fundamentally flawed because SQL syntax is highly flexible, and web applications typically process input through multiple encoding/decoding stages before query execution. The defense can be defeated using the following techniques:

1. **Case Variation**: If the filter is implemented as a simple case-sensitive string check (e.g., `if "' OR '" in input`), an attacker can simply use mixed case or lowercase to bypass it.
   *Example:* `' or '1' = '1`

2. **Whitespace and Comment Bypass**: SQL parsers are flexible regarding whitespace and ignore SQL comments. An attacker can replace the required spaces with tabs, newlines, or SQL comments (`/**/`), or use different URL-encoded whitespace characters. The application's string check will fail to match the pattern, but the database parser will still execute the intended logic.
   *Example:* `'/**/OR/**/1=1--` or `'	OR	'1' = '1` (using a tab character)

3. **Input Encoding Bypass**: Web frameworks typically URL-decode request parameters *after* raw request inspection or validation. If the server checks the raw HTTP payload before decoding, an attacker can submit the payload in URL-encoded form. The filter will see harmless encoded characters, but the web server will decode them before passing the string to the database.
   *Example:* `%27%20OR%20%271%27=%271%27` (which decodes to `' OR '1' = '1`)

4. **Alternative SQL Injection Syntax**: The filter specifically targets the substring `' OR '`. An attacker can bypass authentication using completely different SQL injection payloads that do not contain this exact string, such as `UNION`-based injection or boolean-based injection with different operators.
   *Example:* `' UNION SELECT username, password FROM users--` or `' AND 1=1--`

**Conclusion:**
Static string filtering is brittle and easily circumvented by exploiting the flexibility of SQL syntax and the order of operations in web request processing. The only robust defense against SQL injection is to use **parameterized queries** (prepared statements), which force the database to treat user input strictly as data, completely neutralizing any attempt to inject executable SQL code regardless of formatting or encoding.
```
This matches perfectly. I will output it. 
Proceeds. 
[Output Generation] -> *Proceeds*
