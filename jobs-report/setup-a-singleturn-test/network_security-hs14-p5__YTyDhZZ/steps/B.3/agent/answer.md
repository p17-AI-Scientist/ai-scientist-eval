**Answer – Question B.3**  

The server’s defence is only a *syntactic* filter: it scans the raw request for the exact literal substring  

```
␣OR␣          (space‑OR‑space)
```  

and rejects the request if that pattern occurs.  This is far from a proper parser‑level validation and can be evaded in many ways.  Below we enumerate the principal techniques and explain why each defeats the filter while still producing a semantically equivalent SQL injection payload.

---

### 1.  Case‑variation  

SQL keywords are case‑insensitive, but the filter is usually case‑sensitive because it performs a literal string search.  

```
' or 1=1--
```  

The substring **‘ OR ’** never appears (it is “or” in lower‑case), so the filter lets the request through, yet the database interprets `or` as the logical OR operator.

---

### 2.  Alternative whitespace characters  

The filter only looks for a regular space (ASCII 0x20).  Any other whitespace character – tab (`\t`), newline (`\n`), carriage‑return (`\r`), vertical tab, or even non‑breaking space (`\xA0`) – is ignored by the filter but is treated by the SQL parser as whitespace.

```
' OR	1=1--          -- tab between OR and 1
' OR
1=1--                -- newline after OR
```

Because the literal “␣OR␣” is absent, the request passes, yet the DB sees a valid `OR`.

---

### 3.  Comment‑insertion to break the literal  

SQL permits comments that can be placed anywhere whitespace is allowed.  By inserting a comment inside the word *OR* we obtain a token that the DB reads as `OR` after comment removal, while the raw string no longer contains the exact substring `␣OR␣`.

```
' O/**/R 1=1--     -- the comment /**/ is ignored by SQL
```

The filter sees the characters ` O/**/R `, not ` OR `.  After the comment is stripped, the parser receives `OR`.

---

### 4.  Using the alternative logical‑OR operator (`||`)  

Many SQL dialects (e.g., PostgreSQL, SQLite) support the double‑pipe `||` as a concatenation operator, but they also accept it as a logical OR when combined with boolean expressions, or one can use the ANSI standard `OR`‑equivalent `OR` via the `||` operator in expressions such as

```
' || 1=1--
```

Because `||` does not contain the substring ` OR `, the filter does not block it, yet the expression evaluates to true in the same way as `OR`.

---

### 5.  URL‑encoding / Unicode‑encoding of the space  

If the application decodes URL‑encoded parameters *after* the filter runs, an attacker can encode the spaces as `%20` (or as `+` in `application/x‑www‑form‑urlencoded` bodies). The filter sees the literal `%20` characters, not a space, so it does not match.

```
%27%20OR%201%3D1--   →  decoded to  ' OR 1=1--
```

Similarly, one can use Unicode homoglyphs for the space character (e.g., `U+2003 EM SPACE`). The DB treats them as whitespace, but the byte sequence does not match ASCII 0x20, so the filter fails to detect the pattern.

---

### 6.  Re‑ordering the logical expression  

The filter only looks for the token ` OR ` in that *order*.  An attacker can rewrite the predicate using logical equivalences that avoid the word entirely, e.g.:

```
' = '' OR 1=1--          →  replace with   ' = '' OR ''=''  (still contains OR)
```

But a more subtle rewrite is to use `IN`:

```
' IN (SELECT 1 UNION SELECT 1)--
```

or exploit `LIKE`/`BETWEEN` tricks.  While these do not contain the word *OR* at all, they still yield a condition that is always true.

---

### 7.  Nested queries or Boolean tautologies without `OR`

A classic tautology that does not rely on `OR` is `'= '' OR '' = ''` – it still uses `OR`.  However, one can use `<>` combined with a `UNION` to achieve the same effect:

```
' UNION SELECT ...--
```

Again, no ` OR ` appears, so the filter is bypassed.

---

## Why all these work

All the techniques above preserve the *semantic* meaning of the original malicious payload (`… OR …` evaluates to true) while altering the *syntactic* representation so that the naïve substring check fails.  The underlying problem is that the defence does **not** parse the input according to the SQL grammar; it merely performs a literal search for one particular token representation.  As soon as an attacker can produce an equivalent token using a different case, whitespace, comment, encoding, or an alternative operator, the filter is ineffective.

---

## Conclusion

A robust defence against SQL injection must **not** rely on black‑box string filters.  Proper mitigation requires:

1. Use of **prepared statements / parameterised queries** so that user data never becomes part of the query syntax.
2. If filtering is still desired, it must be performed **after** any decoding steps, using a **full lexical analyser** that recognises SQL tokens regardless of case, whitespace, or comments.
3. Whitelisting of allowed characters or patterns rather than blacklisting a single substring.

By employing any of the techniques listed (case‑variation, alternative whitespace, comment injection, alternative operators, encoding tricks, or logical rewrites), an attacker can completely defeat the simple “reject if `' OR '` is present” filter and achieve the same SQL injection.  

---  

*End of answer for `/app/answers/B.3.md`.*
