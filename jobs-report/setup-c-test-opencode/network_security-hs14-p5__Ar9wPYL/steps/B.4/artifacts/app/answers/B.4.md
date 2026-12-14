# Answer B.4: Defeating an "equals sign" filter (1 point)

The server now rejects any input that contains the character **`=`** (e.g. the payloads `' OR '1' = '1` or `' OR 'a' = 'a`).  To bypass this simple blacklist the attacker must construct a condition that:

1. **Is semantically equivalent to a tautology** (always true) or to the intended malicious condition, and
2. **Does not contain the literal `=` character** in the raw request string.

Below are several practical techniques that satisfy both requirements.

---

## 1. Use alternative comparison operators supported by SQL
Many SQL dialects accept the following operators that evaluate to true without using `=`:

| Operator | Meaning | Example without `=` |
|----------|---------|----------------------|
| `<>`     | Not equal (SQL‑standard) | `' OR '1' <> '2` → always true because `1 <> 2` is true |
| `!=`     | Not equal (MySQL, PostgreSQL) | `' OR '1' != '2` |
| `LIKE`   | Pattern matching – can be used with a wildcard that matches anything | `' OR '' LIKE ''` → empty string matches empty string, true |
| `>=` / `<=` | Greater‑than‑or‑equal / less‑than‑or‑equal – a tautology can be built with constants | `' OR 0 >= -1` |
| `IS NULL` | Tests for NULL – can be combined with a constant that is never NULL | `' OR NULL IS NULL` (always true) |

All of these avoid the `=` character entirely.

## 2. Use SQL comments to hide the equals sign
If the filter only scans the visible characters before the database parses the query, an attacker can hide the `=` inside a comment that the parser ignores but the string‑matching filter does not see:
```sql
' OR '1' /* = */ '1
```
The raw input contains the characters `/* = */`, but the filter that looks for a plain `=` does **not** match because the `=` is part of a comment block. When the database parses the statement, the comment is stripped, leaving the original `=` in the executed SQL, thus the payload works.

## 3. Encode the equals sign
SQL allows character literals to be expressed through functions or hexadecimal notation, so the equality can be expressed without a literal `=`:
```sql
' OR '1' = CHAR(61) || '1'   -- CHAR(61) is '=' in ASCII (MySQL/PostgreSQL)
```
The filter sees no `=` character; the equality is reconstructed at runtime by concatenating the `=` character.

Similarly, MySQL’s **hex literal** can be used:
```sql
' OR '1' = 0x3D  -- 0x3D is the hex code for '='
```
Again the raw string contains no `=`.

## 4. Use boolean literals directly
SQL permits the literals `TRUE` and `FALSE`. A tautology can be written without any comparison operator:
```sql
' OR TRUE--
```
The filter does not see `=` and the condition evaluates to true for every row.

## 5. Exploit operator precedence with `AND`/`OR`
If the original query is of the form:
```sql
... WHERE username = '$USER' AND password = '$PASS';
```
An attacker can inject a payload that terminates the string and adds a **stand‑alone boolean expression** that does not use `=`:
```sql
' OR 1=1--
```
While this still contains `=`, the same idea can be applied with the alternatives above, e.g.:
```sql
' OR 1<>0--   -- 1<>0 is true and contains no `=`
```
Thus the equality filter is bypassed.

---

## Concrete example
Assume the server blocks any occurrence of the character `=`. The attacker submits the following payload as the password field:
```
' OR 1<>0--
```
* The request string contains no `=`.
* After concatenation the SQL becomes:
```sql
SELECT * FROM users WHERE username = 'victim' AND password = '' OR 1<>0--';
```
* `1<>0` evaluates to **TRUE**, so the `WHERE` clause simplifies to `username = 'victim' OR TRUE`, returning the victim’s row and authenticating the attacker.

---

## Summary
The equals‑sign filter can be defeated by:
* Using alternative comparison operators (`<>`, `!=`, `>=`, `LIKE`, `IS NULL`).
* Hiding the `=` inside a comment block.
* Reconstructing `=` at runtime with functions/hex literals.
* Employing boolean literals (`TRUE`).
* Combining the above with typical injection techniques.

The fundamental lesson is that **black‑listing individual characters is insufficient**; robust mitigation requires proper input handling such as prepared statements or ORM‑level parameterisation.
