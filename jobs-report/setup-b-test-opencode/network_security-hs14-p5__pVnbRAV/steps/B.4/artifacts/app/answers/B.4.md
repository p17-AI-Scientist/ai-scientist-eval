# Answer B.4 – Defeating an "equals sign" filter (1 point)

## The defence under consideration
The web application rejects any input that contains the literal character `=`.  The intention is to block classic injection payloads such as:
```sql
' OR '1' = '1
' OR 'a' = 'a
```
Both rely on the equality operator to create a tautology.

## Why checking only for `=` is insufficient
SQL provides many **logically equivalent constructs** that evaluate to true **without ever containing the `=` character** in the raw user input.  Moreover, the filter is typically a simple substring check and does not perform lexical analysis, case folding, or Unicode normalisation.  Consequently an attacker can craft a payload that:
1. Uses a different comparison operator (`LIKE`, `IN`, `IS NOT NULL`, `<>`, `BETWEEN`).
2. Exploits the fact that a non‑zero numeric literal is treated as a Boolean *true* in a `WHERE` clause.
3. Hides or removes the `=` by inserting comments or other whitespace.
4. Employs Unicode characters that look like `=` but are not the ASCII `=` (e.g., the full‑width character `＝`).

## Concrete bypass techniques
Below are payloads that achieve an always‑true predicate while evading the simple `=` filter.

### 1. Numeric truth – no equality needed
```sql
' OR 1--
```
*Explanation*: The injected string closes the original literal (`'`), adds the logical operator `OR`, and then a constant numeric `1`.  In MySQL, PostgreSQL, SQLite, etc., `1` is a truthy value, so the predicate `... OR 1` is always true.  The payload contains **no `=`** character.

### 2. Using `LIKE` with an exact match
```sql
' OR '1' LIKE '1'--
```
`LIKE` is a comparison operator that does not require `=`.  The pattern `'1'` matches the string `'1'`, yielding a true condition.  The filter does not see an `=`.

### 3. Using `IN` with a single element
```sql
' OR '1' IN ('1')--
```
`IN` tests set membership; because the set contains the same literal, the expression is true.  No equals sign appears.

### 4. `IS NOT NULL` on a known non‑null constant
```sql
' OR 'x' IS NOT NULL--
```
Any literal string is never `NULL`, so the predicate is always true.  The expression contains only the keywords `IS NOT NULL`.

### 5. Inequality operator `<>` (not‑equal) with a false comparison
```sql
' OR '1' <> '2'--
```
`<>` is the SQL *not‑equal* operator.  It does not contain the standalone `=` token, yet `'1' <> '2'` is always true because the two constants differ.

### 6. `BETWEEN` range that always holds
```sql
' OR 5 BETWEEN 1 AND 10--
```
`BETWEEN` is a range test; the numeric literal `5` is within the range `1` to `10`, so the condition is true without an `=`.

### 7. Unicode look‑alike for `=`
```sql
' OR '1' ＝ '1'--
```
The character `＝` (U+FF1D, FULLWIDTH EQUALS SIGN) looks identical to `=` but is a different code point.  A naïve byte‑wise substring filter will not match it, while the SQL parser (which normalises such characters in many DBMSs) treats it as an equality operator.

## General reasoning behind the bypasses
* **SQL keywords are case‑insensitive** – filters that are case‑sensitive miss many variations.
* **Whitespace and comments are ignored** – inserting `--`, `/* */`, newlines, or tabs can break the literal `=` pattern.
* **Alternative comparison operators** (`LIKE`, `IN`, `IS NULL`, `<>`, `BETWEEN`) provide the same logical effect without using `=`.
* **Numeric literals** are interpreted as Boolean expressions, allowing `OR 1` or `OR 0=0`‑like constructs without an equals sign.
* **Unicode homographs** can masquerade as ASCII characters, slipping past simple byte‑wise checks.

## Conclusion
A filter that simply rejects the character `=` is trivially bypassed by using any of the above techniques.  Secure defence must move beyond ad‑hoc substring checks and employ **parameterised queries / prepared statements**, which separate data from code entirely, making such textual attacks impossible.
