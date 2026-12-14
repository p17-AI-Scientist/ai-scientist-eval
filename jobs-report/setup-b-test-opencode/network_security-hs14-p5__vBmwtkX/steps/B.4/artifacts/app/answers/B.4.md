# Defeating a Check for the Equals Sign (`=`) in SQL Injection

## The Defence

The server inspects user input for the occurrence of the `=` character and rejects the input if found. This is still a **blacklist-based** defence, now focused on a single character. It is just as fundamentally weak as the `' OR '` check from the previous question.

## Bypass Techniques

### 1. Alternative Comparison Operators

SQL provides several comparison operators that are semantically equivalent to (or as powerful as) `=` but do not contain the `=` character:

- **`<>` (not-equal):** `' OR '1' <> '0`
  This is a tautology — the string `'1'` is indeed not equal to the string `'0'` — so the condition evaluates to **TRUE** for every row. The `=` character is entirely absent.

- **`!=` (not-equal, ANSI standard):** `' OR '1' != '0`
  Like `<>`, this is a tautology that does not use `=`.

- **`<` and `>`:** `' OR '1' < '9`
  This is also always true (the string `'1'` is lexicographically less than `'9'`), and uses no `=`.

### 2. `BETWEEN` / `NOT BETWEEN`

The `BETWEEN` keyword performs a range comparison without using `=`:

```
' OR 1 BETWEEN 0 AND 2
```

This is always true (1 is between 0 and 2) and contains no equals sign.

### 3. `IN` / `NOT IN`

The `IN` operator tests membership in a list:

```
' OR 'x' IN ('x', 'y')
```

This is always true (x is in the list x,y) and contains no `=`.

### 4. `LIKE` / `NOT LIKE`

SQL's `LIKE` operator performs pattern matching:

```
' OR 'a' LIKE 'a'
```

This is always true (the pattern `a` matches the string `a`) and contains no `=`. More powerful, `' OR 'a' LIKE '` would use a wildcard `'%''` to match any string — again, no `=` required.

### 5. `IS NULL` / `IS NOT NULL`

The `IS NULL` construct is a comparison that never uses `=`:

```
' OR username IS NOT NULL
```

If the `username` column contains any non-NULL value in any row, this condition is true and will return all matching rows.

### 6. `EXISTS` / `NOT EXISTS`

`EXISTS` tests for the existence of rows in a subquery:

```
' OR EXISTS (SELECT 1 FROM users)
```

If the `users` table is non-empty, this is always true. No `=` character anywhere.

### 7. Hiding `=` with SQL Comments

If the server's check runs on the raw input but the filter's matching logic is simplistic (e.g., a direct string search), an attacker might obscure the `=` using techniques that the filter does not anticipate. For example, URL-encoding the `=` so that it appears as `%3D` in the HTTP request body — if the filter inspects the raw body before URL decoding but the application decodes before constructing the query, the `=` passes through undetected.

### 8. Unicode / Character Encoding Attacks

Different character encodings can represent the same visual character through different byte sequences. If the filter and the database interpret character encodings differently (e.g., the filter checks UTF-8 bytes but the database interprets the input as a multi-byte encoding like GBK), a multi-byte sequence could be decoded into `=` by the database while the filter sees a different byte pattern that does not contain the UTF-8 representation of `=`. This is a well-known class of vulnerability (e.g., the **GBK NULL-byte injection** in PHP/MySQL).

## Why the Defence Is Fundamentally Broken

Again, the attack surface is **infinite** while the defence is **finite**. The `=` sign is just one character. SQL provides an entire language of comparison constructs — `<>`, `!=`, `<`, `>`, `BETWEEN`, `IN`, `LIKE`, `IS NULL`, `EXISTS`, and many more — any of which can be used to construct a tautological or exploitable condition. An attacker does not need `=` at all.

This is the same fundamental weakness as the previous question: signature-based blacklisting can never exhaustively cover the combinatorial space of syntactic alternatives that SQL provides.

## Conclusion

A check for the `=` character is trivially defeated by using any of SQL's alternative comparison mechanisms: `<>`, `!=`, `<`, `BETWEEN`, `IN`, `LIKE`, `IS NULL`, `EXISTS`, etc. None of these require the `=` character, yet all can be used to construct tautologies or extract data. This reinforces the core lesson: **only parameterized queries (prepared statements) reliably prevent SQL injection**, as they separate the query structure from the data at the protocol level, making the content of user input irrelevant to how it is interpreted by the SQL engine.
