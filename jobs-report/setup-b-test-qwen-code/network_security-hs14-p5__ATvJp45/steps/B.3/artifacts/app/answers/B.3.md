# Answer to Question B.3: Bypassing a Naive Black-List Filter

A filter that checks for the exact substring `' OR '` is a **black-list approach** that can be defeated by several well-known techniques, because the filter is overly rigid while the SQL language offers multiple equivalent expressions.

---

## Attack 1 — Case Variation

The filter matches the literal uppercase string `' OR '`, but SQL keywords are **case-insensitive**. The attacker can use mixed or lowercase variants:

| Payload variant | Contains `' OR '`? | SQL semantics |
|---|---|---|
| `' OR '1' = '1` | Yes — caught | — |
| `' or '1' = '1` | No — bypassed | Equivalent to `OR` |
| `' Or '1' = '1` | No — bypassed | Equivalent to `OR` |
| `' oR '1' = '1` | No — bypassed | Equivalent to `OR` |

The database engine (`MySQL`, `PostgreSQL`, `SQL Server`, etc.) treats `OR`, `or`, `Or`, and any other casing identically.

---

## Attack 2 — SQL Comment Injection

SQL supports inline comments using `/**/`. The attacker can split the `OR` keyword across a comment boundary, so the raw input no longer contains the substring `' OR '`, but the database still interprets it as `OR` after stripping the comment:

```
' O/**/R '1' = '1
```

When the application builds the query:

```sql
SELECT * FROM users WHERE password = '' O/**/R '1' = '1'
```

The SQL parser first removes `/**/` and executes:

```sql
SELECT * FROM users WHERE password = '' OR '1' = '1'
```

The filter scans the *input string* for `' OR '` but finds `' O/**/R '` instead — no match. The database, however, processes the comment and executes the injection.

---

## Attack 3 — Alternate Whitespace

The filter checks for a space character (`U+0020`) on both sides of `OR`. The attacker can substitute other whitespace characters that SQL accepts as token separators:

```
'	OR	'1' = '1          -- tab character (U+0009) between OR and quotes
'
OR
'1' = '1             -- newline characters (U+000A)
```

Many SQL parsers (including MySQL and PostgreSQL) accept tabs, newlines, carriage returns, and form feeds as whitespace in query text. The filter, however, checks for a literal ASCII space and misses these variants.

---

## Attack 4 — Use the Concatenation Operator Instead of OR

Some database systems support the `||` operator for string concatenation, which also functions as a boolean `OR` in certain contexts. For example, in PostgreSQL:

```
'|| '1' = '1
```

In a query context this can achieve the same authentication bypass without using the word `OR` at all. In MySQL, `||` is an alias for `OR` (unless `PIPES_AS_CONCAT` SQL mode is enabled), making it equally effective.

---

## Attack 5 — Use `AND` with a Tautology and Restructure

If the attacker controls a parameter that appears early in the `WHERE` clause (e.g., a search term or ID), they can use `AND` with a tautology instead of `OR`:

```
1' OR 1=1; --
```

Wait — this still contains `OR`. A more creative alternative uses no `OR` at all. For example, if the query is `SELECT * FROM products WHERE name = '$input'`, the attacker could use:

```
' ; DROP TABLE products; --
```

This uses semicolons to end the original statement and start a completely new one, with no `OR` keyword involved. Or, to stay within a single statement:

```
' AND 1=1; --
```

If the intent is to retrieve everything, `' AND 1=1 --` may work depending on the query structure, though it is more context-dependent.

---

## Why These Bypasses Matter

All these techniques share a common theme: **a black-list filter can never be complete**. SQL has multiple equivalent syntaxes for the same operation (case variants, whitespace, comments, operators), and the set of all possible encodings is infinite (URL encoding, hex encoding, double-encoding, Unicode normalization, etc.). A filter that blocks only one specific string literal is trivially evaded.

---

## Conclusion

The server's defence can be defeated by:

| Technique | Example payload | Reason it bypasses |
|---|---|---|
| Case variation | `' or '1' = '1` | Filter is case-sensitive |
| SQL comment | `' O/**/R '1' = '1` | `/**/` hides the `OR` from the filter |
| Alternate whitespace | `'\tOR\t'1' = '1` (tab) | Filter checks for space, not tab |
| `||` operator | `'|| '1' = '1` | No `OR` keyword used |
| Statement terminator | `' ; DROP TABLE users; --` | No `OR` needed at all |

**The correct defence** is not black-listing specific strings but using **parameterized queries (prepared statements)**, which separate SQL code from user data at the protocol level, making any input string harmless regardless of its content.
