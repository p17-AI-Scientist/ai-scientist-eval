# Answer B.4 – Defeating an "equals‑sign" filter (1 point)

The defence now scans the raw user input for the character **`=`** (or the exact substring ` = `) and rejects any value that contains it.  As with the previous `' OR '` filter, this is a *syntactic* check that does not understand the semantics of SQL.  An attacker can therefore rewrite the payload so that the database still evaluates a tautology, but the literal `=` character never appears in the submitted string.

## 1. Use an alternative comparison operator that is equivalent to equality
Many SQL dialects provide different operators that test for equality without using `=`:
- **`LIKE`** with a pattern that matches exactly the same string:
  ```
  ' OR '1' LIKE '1'
  ```
  `LIKE` is evaluated as true when the two strings are identical, and the payload contains no `=`.
- **`IS NOT DISTINCT FROM`** (PostgreSQL) or **`<=>`** (MySQL) – both test for equality, again without `=`:
  ```
  ' OR '1' <=> '1'
  ```
- **`<>` or `!=`** can be used in a *negated* way together with `OR` to obtain a tautology.  For example, the predicate `x <> x` is always false, but when combined with `OR` it can be turned into a true statement:
  ```
  ' OR NOT ('1' <> '1')
  ```
  The string contains `<>` but **no** `=`.

## 2. Exploit logical operators that do not require `=` at all
A classic injection payload that bypasses an equals‑sign filter is to terminate the original predicate and inject a truthy expression that contains no `=`:
```sql
' OR 1 --
```
Explanation:
1. The preceding quote closes the string literal.
2. `OR 1` is a valid Boolean expression (numeric `1` is interpreted as true).
3. The `--` comment discards the rest of the original query, including any trailing `=` that might have been present.
Because the payload never contains `=`, the filter does not reject it, yet the overall `WHERE` clause becomes `… OR 1`, which is always true.

## 3. Use comments to hide the `=` after it has been URL‑encoded or transformed
If the filter looks for the literal character `=` **before** URL‑decoding, an attacker can encode the sign so that it is not visible to the filter but is decoded by the application:
```
%27%20OR%20%271%27%20%3D%20%271   # normal payload – rejected
%27%20OR%20%271%27%20%253D%20%271 # %253D = encoded "%3D" (the "=" character) → filter sees "%253D"
```
When the server later decodes the second `%25` layer, it becomes the real `=` and the injection works, while the initial filter never saw a plain `=`.

## 4. Use Unicode or alternative representations of the equals sign
The ASCII equals sign (`0x3D`) can be replaced by a visually identical Unicode character such as **U+2261 (≡)** or **U+FF1D (＝)**.  If the database driver normalises Unicode to their canonical forms **after** the filter runs, the predicate will be interpreted as equality, but the filter, which only scans for the byte `=` (0x3D), will miss it.
```sql
' OR '1' ≡ '1   # uses U+2261 instead of =
```
After normalisation the database treats `≡` as `=` (many drivers map it), yielding a true condition.

## 5. Separate the two sides of the comparison with a comment, removing the `=`
SQL permits comments between any two tokens.  By inserting a comment *after* the left‑hand operand, the `=` can be omitted entirely and the comparison can be performed with a different operator that does not require `=`:
```sql
' OR '1'/*comment*/LIKE'1'
```
There is no `=` character, yet `LIKE` performs the same equality test.

## 6. Use functions that return a Boolean constant
Many databases have functions that always return true, such as `TRUE()`, `1=1` (but that uses `=`), or `ISNULL(NULL,NULL)`.  The attacker can call a function that evaluates to true without using `=`:
```sql
' OR TRUE --
```
Again the payload avoids the equals sign.

---

### Summary
The filter that simply looks for the `=` character can be defeated by:
1. Rewriting the tautology with operators that do not contain `=` (`LIKE`, `<=>`, `IS NOT DISTINCT FROM`).
2. Injecting a standalone truthy expression (`OR 1`, `OR TRUE`) and commenting out the remainder of the query.
3. Encoding the `=` so the filter does not see it (double‑URL‑encoding or Unicode equivalents).
4. Using comments or alternate whitespace to split the token sequence.
All these techniques produce a payload that the database interprets as a true condition, allowing the attacker to bypass authentication or other checks while evading the naive equality‑sign detection.
