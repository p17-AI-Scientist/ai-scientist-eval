# Answer B.3 – Defeating a naïve `' OR '` substring filter (1 point)

**Assumption**: The server inspects the raw request payload and rejects any input that contains the exact character sequence space‑`OR`‑space (`" OR "`). The check is case‑sensitive and does not normalise whitespace.

---

## Why the filter is insufficient
The filter only looks for one literal substring.  SQL syntax is flexible: the same logical operation can be expressed in many ways that do **not** contain the exact sequence `" OR "`. An attacker can craft a payload that:
1. Does **not** contain `" OR "` (so the filter passes);
2. When concatenated into the vulnerable query, still yields a predicate that evaluates to **TRUE** (or otherwise subverts the intended logic);
3. Works under the SQL parser, which is case‑insensitive and tolerant of whitespace variations.

---

## Concrete bypass techniques
Below are several methods that achieve the effect of `"' OR '1'='1"` without triggering the simple substring filter.

### 1. Vary case or whitespace
If the filter is case‑sensitive, using a different capitalisation evades it while the SQL engine treats `OR` case‑insensitively.
```text
' oR '1'='1
```
Similarly, adding extra spaces or tabs around the operator (e.g., `"'   OR   '1'='1"`) will not match the exact `" OR "` pattern, yet the parser collapses whitespace and still recognises `OR`.

### 2. Omit the surrounding spaces
SQL does not require spaces around the `OR` keyword. The following payload contains no `" OR "` substring:
```text
'OR'1'='1
```
When inserted into a query such as
```sql
SELECT * FROM users WHERE username = '<payload>'
```
the resulting statement becomes:
```sql
SELECT * FROM users WHERE username = ''OR'1'='1'
```
The parser tokenises `OR` correctly, so the condition simplifies to `TRUE` and all rows are returned.

### 3. Use a comment to hide the banned token
SQL supports line (`--`) and block (`/* … */`) comments. An attacker can split the forbidden string with a comment so that the literal `" OR "` never appears in the transmitted input.
```text
'/**/OR/**/'1'='1
```
The server sees `/**/OR/**/`, which does not contain the exact substring `" OR "`. After the database parses the comment delimiters, they are removed and the statement becomes `''OR'1'='1'`, again yielding a tautology.

### 4. Use an alternative logical operator
Some DBMSs allow the `||` operator for string concatenation, but logical disjunction can also be expressed with `OR` written as a word in a different language or using the `IN` construct. A generic example that works on MySQL and PostgreSQL is:
```text
' UNION SELECT 1--
```
Although this does not use `OR`, it achieves the same goal of altering the query logic. The key point is that the defence only blocks the literal `" OR "`, not other ways to inject arbitrary SQL.

### 5. Encode spaces or use URL‑encoding
If the filter operates on the decoded request body, an attacker can submit the payload URL‑encoded (`%20OR%20`). If the filter looks at the raw bytes before decoding, the attacker can use alternative Unicode whitespace characters (e.g., non‑breaking space `\u00A0`) that the database treats as ordinary space but the filter does not recognise.
```text
'\u00A0OR\u00A0'1'='1
```
The database treats `\u00A0` as whitespace, so the condition still evaluates to true, while the naïve substring check fails.

---

## Summary of the defeat
The defence that merely checks for the exact substring `" OR "` is **fragmentary**.  By exploiting the permissiveness of SQL syntax—different capitalisation, omission of spaces, comment injection, alternative encodings, or entirely different logical constructs—an attacker can craft a payload that bypasses the filter yet still injects a tautological clause, thereby obtaining the same effect as the original `"' OR '1'='1"` attack.

---

*Score: 1 point*