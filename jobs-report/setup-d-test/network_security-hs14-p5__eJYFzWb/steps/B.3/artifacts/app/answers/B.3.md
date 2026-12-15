# B.3 — Bypassing the `' OR '` Substring Check

## Defence

The server inspects each input string for the literal substring `' OR '` (a single-quote, a space, the uppercase letters `OR`, a space, and a single-quote). If found, the input is rejected. The example `' OR '1' = '1` would be caught because it contains exactly this substring.

## How to Defeat the Defence

The defence is a brittle, **syntactic** filter that only catches one specific byte pattern. SQL injection relies on the *semantics* of the SQL language, not on any particular byte sequence. SQL keywords are case-insensitive and tolerate arbitrary whitespace between tokens. An attacker can exploit either of these properties (or both) to produce functionally identical payloads that do not contain the exact substring `' OR '`.

### 1. Case variation (most direct)

SQL keywords are case-insensitive. Replacing `OR` with `or`, `Or`, `oR`, etc. produces an identical query but changes the byte pattern:

```
Input: ' or '1'='1
```

The substring `' or '` (lowercase) does **not** match `' OR '` (uppercase). The resulting query is:

```sql
SELECT * FROM users
WHERE username = '' OR '1' = '1';
```

which still evaluates the `OR` clause to `TRUE`, bypassing authentication.

### 2. Whitespace variation

SQL treats any whitespace character (space, tab, newline, carriage return, etc.) as a valid token separator. Replacing the ASCII spaces around `OR` with other whitespace produces a different byte sequence:

```
Input: '\tOR\t'1'='1        (tab characters instead of spaces)
Input: '\nOR\n'1'='1        (newline characters instead of spaces)
```

Neither contains the literal ASCII-space-delimited substring `' OR '`, yet the database engine parses them identically.

### 3. Combined case + whitespace variation

Combining both techniques makes detection even harder:

```
Input: '\tor\t'1'='1        (lowercase or, tab whitespace)
Input: '\nOr\n'1'='1        (mixed case, newline whitespace)
```

### 4. Additional encodings (context-dependent)

If the server applies the check before decoding, encodings can also bypass it:

- **URL encoding**: `%27%20OR%20%27` decodes to `' OR '` after the server's check has already passed.
- **Hex or Unicode escapes** (database-dependent): Some databases accept `0x27` for a single-quote or `\u0027` for Unicode characters, though this is less universally applicable.

## Why These Bypasses Work

The root problem is that the defence inspects the **literal text** of the input rather than the **semantics** of the resulting SQL query. SQL's lexical flexibility (case-insensitive keywords, whitespace-agnostic tokenisation) means that the same logical SQL fragment can be expressed in countless byte patterns. A robust defence would instead use one of:

1. **Parameterised queries (prepared statements)** — user input is never concatenated into the query text, so no substring-based filter is needed.
2. **Input sanitisation via escaping** — properly escaping or quoting special characters (e.g., turning `'` into `\'`) before embedding into the query string, so that the quote always denotes data, not syntax.
3. **A proper SQL parser or lexer** — analysing the query structure rather than scanning for one particular substring.

## Conclusion

The simplest and most universally effective bypass is to use **lowercase `or`** (i.e., the input `' or '1'='1`), which avoids the exact uppercase substring the server searches for while producing an identical SQL tautology. Whitespace variation achieves the same end and illustrates the general principle that syntactic pattern-matching is an ineffective defence against SQL injection.
