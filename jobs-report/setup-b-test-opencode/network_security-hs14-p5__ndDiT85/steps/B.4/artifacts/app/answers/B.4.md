# Answer B.4 – Defeating an "equals sign" filter (1 point)

**Assumption**: The server scans the raw user input for the literal character `=` (the equals sign) and rejects any request that contains it. The check is a simple substring search; it does not perform any normalisation, case‑folding or decoding.

---

## Why the filter can be bypassed
SQL provides many ways to express a *truthy* condition without using `=`.  An attacker only needs to produce a predicate that evaluates to **TRUE** (or otherwise subverts the intended logic) while avoiding the banned character.  The following techniques achieve that.

---

## 1. Use a boolean literal or numeric truth value
Many DBMSs interpret the integer `1` (or the literal `TRUE`) as a true Boolean value.
```text
' OR 1--
```
When inserted into a vulnerable query such as
```sql
SELECT * FROM users WHERE username = '<payload>'
```
the final statement becomes
```sql
SELECT * FROM users WHERE username = '' OR 1--'
```
`OR 1` is always true, and the trailing `--` comments out the rest of the line.  No `=` appears in the payload.

Similarly, on PostgreSQL or MySQL you can use the explicit Boolean literal:
```text
' OR TRUE--
```
Again, no equals sign is needed.

---

## 2. Use an alternative comparison operator
The equality operator has synonyms that are not the plain `=` character:
- `<>`   (not equal) – can be combined with a tautology like `<> ''`.
- `!=`   (MySQL supports this).  A payload such as
  ```text
  ' OR 1!=0--
  ```
  evaluates to true without using `=`.
- `LIKE` – a string‑matching operator that does not involve `=`.
  ```text
  ' OR 'a' LIKE 'a'--
  ```
  The `LIKE` clause yields true for every row.
All of these avoid the forbidden `=` character.

---

## 3. Use the `IS` or `IS NOT` construct
SQL permits null‑testing operators that contain no `=`:
```text
' OR 1 IS NOT NULL--
```
`IS NOT NULL` is always true for the constant `1`, and the payload contains no equals sign.

---

## 4. Exploit comment‑insertion to hide the equals sign
If the filter simply looks for `=` but does **not** strip comments, an attacker can place the `=` inside a comment that later gets removed by the parser, while the surrounding logic remains valid.
```text
' OR /*=*/ '1'/*=*/='1'--
```
The raw input contains an `=` inside the comment delimiters `/*=*/`, but many naïve filters either miss it or treat the comment characters as breaking the pattern. After the DB parses, the comment is discarded and the expression reduces to a tautology, yet the original payload may pass the simple `=` check depending on implementation.

---

## 5. Encode the equals sign differently
If the filter runs **before** URL‑decoding, an attacker can send the character as `%3D` (percent‑encoded) or use an alternative Unicode character that the parser treats as an equals sign (e.g., the full‑width equals `＝` U+FF1D). The DB engine normalises it to `=` while the filter, looking at the raw bytes, does not see the plain `=`.
```text
' OR '1' %3D '1' --
```
When the HTTP request is decoded, the DB sees `=` and the payload works, but the naïve filter missed it.

---

## 6. Omit the equality altogether – use short‑circuit logic
SQL’s logical operators short‑circuit, so the attacker can simply terminate the preceding predicate and inject a stand‑alone true literal.
```text
' OR 1/*
```
The trailing comment discards the rest of the query; the expression `OR 1` makes the whole `WHERE` clause true.

---

## Summary of the defeat
The filter that blocks the `=` character is **overly narrow**.  By employing:
- boolean literals (`TRUE`, `1`),
- alternative operators (`!=`, `<>`, `LIKE`, `IS NOT NULL`),
- comment tricks, or
- encoded representations of `=`,
an attacker can craft a payload that bypasses the check while still producing a tautological condition that grants full access.

---

*Score: 1 point*