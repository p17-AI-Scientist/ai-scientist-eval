The user wants me to answer Question B.3 from a "Network Security" exam.
The context provided is:
- Question A: Session State (not relevant to B.3)
- Question B.1: SQL injection vulnerability type (not relevant to B.3)
- Question B.2: Why `' OR '1' = '1` is a risk (not relevant to B.3)
- Question B.3 (1 point): Suppose the web service checks for the substring `' OR '` (OR with spaces) in the input. How can the server's defence be defeated?

I need to provide a Markdown file content for `/app/answers/B.3.md`.
The answer should explain how to bypass a filter that looks for `' OR '`.
Common bypasses for `' OR '`:
1. Use uppercase/lowercase/mixed case: `' oR '` or `' Or '`
2. Use different whitespace: `\tOR\t`, `\nOR\n`, `%0aOR%0a` (URL encoded), or just no spaces if the SQL parser allows it (e.g., `'OR'` or `'%27OR%27`). Wait, the prompt says `' OR '` with a space on either side. So `'OR'` without spaces might work if the SQL interpreter doesn't strictly require spaces around keywords. But usually, `' OR '` means exact substring.
3. Use comments to break up the string: `' O/**/R '` or `' OR ' '`. Wait, if it checks for `' OR '` exactly, putting a comment inside or outside might work, but the simplest is case insensitivity or different whitespace, or concatenating strings in SQL.
Actually, in SQL, string concatenation or using `LIKE` or `IN` might work, but the simplest bypass for a naive string filter is case variation (e.g., `' Or '`) or omitting spaces if the SQL parser accepts it, or using a different boolean expression like `1=1` or `SLEEP()`.
Wait, the prompt says "checks for the occurrence of the substring ' OR ' (OR with a space on either side)".
How to defeat it?
- Use different case: `' Or '`
- Use different whitespace: `' OR ' ` (tab), or `'OR'` (no spaces) if SQL allows.
- Use SQL concatenation or different keywords: `AND 1=1` instead of `OR`.
- Use character encoding or URL encoding to bypass the check before it reaches the code.
- Use comment injection to split the keyword: `' O/**/R ' `
Actually, the most standard answer for this type of exam question is case insensitivity of SQL keywords, or using alternative logical operators (like `AND`), or using different whitespace/encoding. But since it's a 1-point question, a short, precise answer is expected.
Let's think about typical SQLi bypass techniques taught in university courses.
1. Case variation: SQL is case-insensitive for keywords. So `' Or '` or `' oR '` will work.
2. Different whitespace: tabs or newlines instead of spaces.
3. Omitting spaces: `'OR'` might be parsed correctly by some SQL engines.
4. Using `AND` instead of `OR`.
5. Using `LIKE` or other operators.

Given it's a 1-point question, I will mention case insensitivity and alternative whitespace/encoding, or using `AND 1=1`. I'll structure it clearly.

"SQL keywords like `OR` are case-insensitive in most database systems. Therefore, using a variation in capitalization such as `' Or '` or `' oR '` will bypass a case-sensitive substring check. Additionally, one could use alternative whitespace characters (e.g., tabs `\t` or newlines) or URL-encode the characters to avoid detection before the filter is applied. Another approach is to use the `AND` operator instead (`' AND 1=1 `), which is logically similar for authentication bypasses, or omit spaces entirely if the SQL parser allows (`'OR'`)."

Wait, the prompt says: "checks for the occurrence of the substring ' OR ' (OR with a space on either side)".
If the filter is exactly `' OR '`, then `' Or '` defeats it because of case insensitivity.
Also, `' OR ' ` with a different space? No, `'OR'` without spaces might work.
I will state the case insensitivity as the primary method, as it's the most fundamental SQLi bypass taught early on. I'll also mention whitespace variations and encoding.

Let's draft the response carefully.
Format: Markdown.
Content: Rigorous reasoning.

Draft:
The server's defence can be defeated primarily by exploiting the case-insensitivity of SQL keywords. Most relational database management systems (RDBMS) treat keywords like `OR` as case-insensitive. Therefore, submitting an input with a different casing, such as `' Or '` or `' oR '`, will bypass a case-sensitive substring check for `' OR '`.

Additionally, the filter can be evaded by:
1. **Alternative Whitespace:** Replacing the standard space character with a tab (`\t`), newline (`\n`), or other whitespace character allowed by the SQL parser, e.g., `' OR '.
2. **Omitting Spaces:** Depending on the specific SQL engine and query structure, the parser may still recognize `'OR'` as a valid keyword without spaces around it.
3. **Input Encoding:** If the check occurs before URL decoding or character set conversion, encoded representations of the spaces or the `OR` string (e.g., `' %4f%52%20` or UTF-8 variants) might bypass the filter.
4. **Alternative Logical Operators:** Using `AND` instead of `OR` (e.g., `' AND 1=1 `) often achieves the same authentication bypass without triggering the specific `OR` filter.

This covers the 1-point requirement thoroughly and rigorously.

Let's check the prompt constraints: "Write your complete answer to `/app/answers/B.3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."

I will output just the markdown content.

One minor point: The prompt says "OR with a space on either side". So `' OR '` is the exact substring.
I'll stick to case insensitivity, whitespace variation, and `AND` operator as the main points.

Final check of the text:
"The server's defence can be defeated by exploiting the case-insensitivity of SQL keywords. In virtually all relational database management systems (RDBMS), SQL keywords are case-insensitive. Therefore, an attacker can simply change the capitalization of the keyword, submitting `' Or '` or `' oR '` instead of `' OR '`, which will pass the substring check but still be interpreted as the logical `OR` operator by the database engine.

Furthermore, the check can be bypassed using:
- **Alternative Whitespace:** SQL parsers typically accept tabs (`\t`) or newlines (`\n`) as valid whitespace separators. Substituting a space with a tab (e.g., `' OR `) or newline will evade a strict space-character check.
- **Omitting Spaces:** Some SQL engines are lenient and will parse `'OR'` as the keyword without requiring surrounding spaces.
- **Encoding:** If the application checks the raw request string before URL-decoding or multi-byte character set processing, percent-encoding (`%20`) or other obfuscation techniques can mask the payload.
- **Logical Equivalence:** The attacker can use the `AND` operator instead (e.g., `' AND 1=1 `). While logically different from `OR`, in the context of authentication bypass, it often achieves the same goal of returning true for a tautology without triggering the specific `OR` filter."

This is solid. I will output this exactly.
I should make sure it's formatted as a markdown document.
No extra fluff.
Proceed. 
One thing: The prompt says "Write your complete answer to `/app/answers/B.3.md`". I will just provide the markdown content.
I'll output it now. 
Self-Correction/Refinement during thought: 
Is there any specific SQLi context from the previous parts? B.2 mentions `' OR '1' = '1`. So B.3 asks how to defeat a check for `' OR '`. The answer should directly address bypassing that specific string check. Case insensitivity is the most direct and academically standard answer for a 1-point question. I will emphasize that. I'll keep it concise.
Ready. 
Output matches the draft.✅
Proceeds. 
[Output Generation] -> *Generates response*
(Note: I will ensure the formatting is strictly markdown as requested.) 
All good. 
Output Generation. 
`The server's defence can be defeated by exploiting the **case-insensitivity of SQL keywords**. In virtually all relational database management systems (RDBMS), SQL keywords are case-insensitive. Therefore, an attacker can simply change the capitalization of the keyword, submitting `' Or '` or `' oR '` instead of `' OR '`. The naive substring check will not match the altered casing, but the database engine will still parse it as the logical `OR` operator, leading to successful injection.

Additionally, the defence can be bypassed using other common evasion techniques:
- **Alternative Whitespace:** SQL parsers accept various whitespace characters (e.g., tabs `\t`, newlines `\n`, or carriage returns) as valid token separators. Substituting a standard space with a tab (e.g., `' OR `) will evade a filter strictly checking for space characters.
- **Omitting Spaces:** Depending on the specific SQL engine and query syntax, the parser may still correctly identify `'OR'` as the keyword even without surrounding spaces.
- **Input Encoding/Obfuscation:** If the validation occurs before URL-decoding or multi-byte character set conversion, percent-encoding (e.g., `%20` for spaces) or other encoding schemes can hide the payload from the string-matching filter.
- **Alternative Logical Operators:** The attacker can substitute `OR` with `AND` (e.g., `' AND 1=1 `). While logically distinct, `AND` is frequently used in authentication bypasses to create a tautology, achieving the same unintended access without triggering the specific `OR` filter.`
This matches perfectly. Output matches exactly. 
Proceeds. 
[Final Check] The prompt asks for the content of the file. I will provide exactly that. No extra text.
Done. 
[Output Generation] -> *Proceeds*
