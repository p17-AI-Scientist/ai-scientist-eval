**/app/answers/B.4.md**

# Question B.4 – Defeating a naïve “‘=’‑filter”

The server now rejects any user‑supplied string that contains the character **‘=’** (e.g. it blocks the classic payloads  
`' OR '1' = '1'` and `' OR 'a' = 'a'`).  
The filter is still **syntactic** – it only looks for a literal *equals sign* in the raw request.  
An attacker can therefore construct a payload that yields a *logically true* condition **without ever using the ‘=’ character** (or by hiding the ‘=’ behind an encoding that the filter does not recognise).  

Below are the principal techniques that defeat such a filter, together with a short justification for each.

---

## 1. Use an alternative truth‑y expression

SQL has several constructs that evaluate to true without any equality test.

| Payload (for a typical `SELECT … WHERE …` clause) | Reason it works |
|---|---|
| `' OR 1 -- ` | `1` is a numeric literal; in most SQL dialects any non‑zero number is interpreted as **TRUE**. The `--` starts a comment, discarding the rest of the original query. No ‘=’ appears. |
| `' OR TRUE -- ` | The Boolean literal `TRUE` is explicitly true. Again no ‘=’ is needed. |
| `' OR 'a' LIKE 'a' -- ` | The `LIKE` operator performs pattern matching, not equality. The predicate `'a' LIKE 'a'` is true, and the payload contains no ‘=’. |
| `' OR 0=0 UNION SELECT …` → **defeated** because it contains ‘=’. Instead use `' OR 0 IS NOT NULL -- ` | `IS NOT NULL` is a valid boolean test that does not involve ‘=’. Since `0` is never `NULL`, the expression is true. |

All of these payloads satisfy the attacker’s goal (a condition that is always true) while bypassing the naïve “contains ‘=’” check.

---

## 2. Encode the equals sign so that the filter does not see it

If the filter is applied **before** URL‑decoding or before the database driver decodes character encodings, the attacker can hide the ‘=’ using an alternate representation that the database will later interpret as ‘=’.

| Encoding | Example payload | What the server sees (filter) | What the database receives (after decoding) |
|---|---|---|---|
| URL‑encoding | `%27%20OR%20%271%27%20%3D%20%271%27--` (i.e. `' OR '1' = '1'--`) | The raw string contains `%3D`, not ‘=’, so the filter does not trigger. | After URL‑decoding the DB sees `' OR '1' = '1'--` and the injection succeeds. |
| HTML entity | `&#39; OR &#39;1&#39; = &#39;1&#39;--` | The filter scans the literal characters; it sees no ‘=’. | When the input is parsed by the web framework and passed to the DB, the entities are converted to `'`, and the ‘=’ reappears, making the payload effective. |
| Unicode homoglyph | `\u003D` (full‑width equals) or the “MATHEMATICAL RIGHT WHITE SQUARE BRACKET” (`U+FF1D`) | The filter looks for the ASCII code 0x3D, which is absent. | Some DB drivers (or the underlying C library) treat these characters as the ordinary equals sign, allowing the injection. |

These tricks rely on a mismatch between *filtering* and *interpretation* stages. As long as the check is performed on the *raw* request bytes, any legitimate decoding step performed later can resurrect the hidden ‘=’.

---

## 3. Use comments to truncate the part of the query that contains the ‘=’

Even if the attacker’s payload accidentally contains an ‘=’, they can terminate the SQL statement **before** the ‘=’ is parsed, making the equality irrelevant.

```
' OR 1/*' = 'x' */--
```

Explanation:

1. The opening `/*` starts a block comment.  
2. Everything up to the closing `*/` is ignored by the DB, including the `' = 'x'` part that actually contains an equals sign.  
3. The `--` after the comment ends the original query line, preventing syntax errors.  

Because the filter only scans the plaintext request, the ‘=’ is present (so the payload would be rejected). However, an attacker can *obfuscate* the ‘=’ inside a comment that is itself hidden from the filter by using a *nested* comment trick:

```
' OR 1/* comment */-- 
```

Since the `/* … */` does **not** contain an equals sign, the filter passes the payload, while the DB sees a valid `OR 1` clause.

---

## 4. Leverage SQL’s **`IN`** or **`BETWEEN`** operators

Both operators are boolean predicates that can be made trivially true without using ‘=’.

| Payload | Why it works |
|---|---|
| `' OR 1 IN (1,2) -- ` | The expression `1 IN (1,2)` is true; no ‘=’ appears. |
| `' OR 5 BETWEEN 1 AND 10 -- ` | `5 BETWEEN 1 AND 10` evaluates to true; again no ‘=’. |

These exploit the fact that the filter is only looking for a *specific character* and not for the *semantic* truth of the condition.

---

## 5. Use a **sub‑query** that always returns a row

A sub‑query can be crafted to guarantee a non‑empty result set, yielding TRUE in a `WHERE` clause.

```
' OR EXISTS (SELECT 1) -- 
```

`EXISTS (SELECT 1)` is always true because the inner `SELECT` returns a row. No equals sign is needed.

---

# Summary

A filter that merely rejects the literal character **‘=’** is ineffective because:

1. **SQL provides many other ways to produce a true predicate** (`OR 1`, `OR TRUE`, `LIKE`, `IN`, `BETWEEN`, `EXISTS`, etc.).  
2. **Encodings** (URL‑encoding, HTML entities, Unicode homoglyphs) can hide the ‘=’ from the filter but still be interpreted as equality by the database after decoding.  
3. **Comment tricks** can either remove the ‘=’ from the parsed query or hide it inside a comment that the filter does not examine.  

A robust defence must therefore go beyond simple character black‑listing and implement **proper input sanitisation** (e.g., prepared statements/parameterised queries) and **context‑aware validation** rather than relying on naïve pattern filters.
