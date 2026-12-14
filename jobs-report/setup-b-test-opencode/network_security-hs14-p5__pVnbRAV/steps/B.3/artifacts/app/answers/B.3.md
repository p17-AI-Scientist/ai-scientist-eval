# Answer B.3 – Defeating a naïve `' OR '` substring filter (1 point)

## The defence
The server rejects any input that contains the exact literal substring **`' OR '`** (single‑quote, space, capital O, capital R, space).  This is intended to block the classic injection payload `' OR '1' = '1`.

## Why the filter is insufficient
The filter only looks for one *exact* character sequence.  SQL is a language that accepts many **equivalent syntactic forms** for the same logical operation, and the filter does not normalise input before the check.  Consequently an attacker can supply a payload that:
1. **Uses a different case** (`or`, `Or`, `oR`).
2. **Introduces alternative whitespace** (tab `\t`, newline `\n`, multiple spaces, or comment delimiters) that break the literal `' OR '` pattern.
3. **Employs SQL comments** to hide or split the offending token.
4. **Leverages string concatenation** or other operators that avoid the exact substring.

## Concrete bypass techniques
Below are several payloads that achieve the same logical effect – a tautology that makes the `WHERE` clause always true – while evading the simple substring check.

### 1. Case‑variation
```sql
' or '1'='1
```
The sequence contains `' or '` (lower‑case `or`).  The filter looking for `' OR '` does not match, yet the SQL engine treats `or` case‑insensitively, producing the same tautology.

### 2. Alternate whitespace characters
```sql
'\tOR\t'1'='1   -- using tabs instead of spaces
```
Tabs (`\t`) are whitespace for the SQL parser but break the exact `' OR '` pattern.

### 3. SQL comment to split the token
```sql
'/**/OR/**/''1'='1
```
`/**/` is a block comment in MySQL/PostgreSQL.  After removal by the parser the statement reads `' OR ''1'='1`.  The literal `' OR '` never appears in the raw input, so the filter passes.

### 4. Inline comment after the quote
```sql
'--
OR '1'='1
```
The double‑dash starts a line comment, so the parser sees the `OR` on the next line as part of the SQL, but the original string does not contain `' OR '`.

### 5. Using the logical operator `||` (string concatenation) to build `OR`
```sql
' O' || 'R ' || '1'='1
```
When concatenated, this becomes `OR`.  The filter never sees the contiguous `' OR '` substring.

## General reasoning
* **SQL is case‑insensitive** for keywords, so any case permutation defeats a case‑sensitive filter.
* **Whitespace is flexible** – spaces, tabs, newlines, and comments are all treated as delimiters.  By inserting a non‑space whitespace character, the exact `' OR '` pattern disappears.
* **Comments can be injected** to separate the characters of `OR` while preserving their logical meaning to the parser.
* **String concatenation or other operators** can rebuild the keyword at parse time, again avoiding the literal.

Because the filter does not perform lexical analysis or normalisation, any of the above payloads will be accepted, reaching the database unchanged and allowing the attacker to inject a tautology, thereby bypassing authentication or any other conditional logic.

---

**Conclusion** – A simple substring check for `' OR '` is trivially evaded by using case variations, alternative whitespace (including comments), or expression‑building techniques.  Robust defence must employ proper **parameterised queries** or rigorous **whitelisting/escaping**, not ad‑hoc substring filters.
