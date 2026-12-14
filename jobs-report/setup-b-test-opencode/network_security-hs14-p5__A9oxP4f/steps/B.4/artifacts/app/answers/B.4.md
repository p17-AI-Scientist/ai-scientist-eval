# Question B.4: Defeating a Blocklist Defence That Blocks the Equals Sign

When the server checks for the presence of the equals sign (`=`) in user input to prevent SQL injection payloads like `' OR '1' = '1`, this defence is equally brittle and easily defeated. SQL provides numerous alternative comparison operators and constructs that achieve the same effect without ever using `=`.

## 1. Use Alternative Comparison Operators

SQL supports several comparison operators that are logically equivalent to `=`:

- **`IS` / `IS NOT`**: Used for NULL comparisons. For example:
  ```
  ' OR 1 IS NOT NULL --
  ```
  Since `1 IS NOT NULL` evaluates to `TRUE`, the WHERE clause becomes a tautology, returning all rows — no `=` used at all.

- **`LIKE`**: SQL's pattern-matching operator:
  ```
  ' OR 'abc' LIKE 'abc' --
  ```
  This always evaluates to `TRUE`. Again, no equals sign appears.

- **`IN`**: Tests membership in a set:
  ```
  ' OR 1 IN (1) --
  ```
  `1 IN (1)` is `TRUE`. No `=` used.

- **`BETWEEN`**: Tests a range:
  ```
  ' OR 1 BETWEEN 0 AND 2 --
  ```
  Always `TRUE`. No `=` needed.

- **`IS TRUE` / Boolean expressions**:
  ```
  ' OR TRUE --
  ```
  Some SQL dialects (PostgreSQL, for instance) support the `TRUE` keyword directly. This is a tautology with no operators at all.

## 2. Use Comparison Operators for Inequality or Ordering

Instead of testing equality, use other comparison operators that still allow the attacker to manipulate query logic:

- **Greater-than / less-than**:
  ```
  ' OR 'a' > 'Z' --
  ```
  This is always `TRUE` (since `'a' > 'Z'` is true in ASCII order). No `=` used.

- **`>=` / `<=`**:
  ```
  ' OR 1 >= 0 --
  ```
  Always `TRUE`.

- **`<>` / `!=`**:
  ```
  ' OR 'a' <> 'b' --
  ```
  Always `TRUE`. Neither `<>` nor `!=` contains an equals sign by itself (though note: some overly broad checks might also flag these; but many simple checks only look for a standalone `=`).

## 3. Exploit SQL Functions Instead of Comparison Operators

SQL provides built-in functions that can produce boolean or numeric results without any comparison operator:

- **`LENGTH()` / `CHAR_LENGTH()`**:
  ```
  ' OR LENGTH('abc') > 2 --
  ```
  Always `TRUE`.

- **`MOD()`**:
  ```
  ' OR MOD(5,2) != 0 --
  ```

- **`ROUND()` / `ABS()`**:
  ```
  ' OR ABS(-1) > 0 --
  ```

- **`COALESCE()`** / **`IFNULL()`** / **`IF()`**:
  ```
  ' OR COALESCE(NULL, 1) > 0 --
  ```

## 4. Stacked Queries and Other SQL Constructs

The attacker can abandon the tautology approach entirely and use other SQL injection vectors:

- **Stacked queries** (if the database supports semicolon-delimited batches):
  ```
  ; DROP TABLE users; --
  ```
  No `=` is needed.

- **UNION-based injection**:
  ```
  ' UNION SELECT 1, username, password FROM users --
  ```
  Extracts data from other tables. No `=` used.

- **`CASE WHEN` expressions**:
  ```
  ' OR CASE WHEN 1=1 THEN 1 ELSE 0 END = 1 --
  ```
  Wait — this still uses `=`. A better example:
  ```
  ' OR CASE WHEN TRUE THEN 1 ELSE 0 END --
  ```
  Some databases accept this.

- **Hex or binary string encoding**:
  ```
  ' OR 0x31 = 0x31 --
  ```
  If the check only looks for ASCII `=`, hex-encoded strings might bypass certain naive validators (though this still uses `=`). A cleaner hex example:
  ```
  ' OR CHAR(49) > CHAR(48) --
  ```
  `CHAR(49)` produces `'1'` and `CHAR(48)` produces `'0'`, so `'1' > '0'` is always `TRUE`.

## 5. Encoding and Escape Mechanisms

If the check is performed before character decoding, various encodings can hide the equals sign:

- **URL encoding**: `%3D` is the URL-encoded form of `=`. If the server checks the raw input before URL-decoding:
  ```
  ' OR 'a' %3D 'a' --
  ```
  The check sees `%3D` and passes; after decoding, the database sees `=`.

- **Unicode/UTF-8 encoding**: Depending on the application's character processing, certain Unicode forms of `=` might bypass a naive byte-level check.

- **ASCII/numeric HTML encoding** (in HTTP request bodies):
  ```
  ' OR 'a' &#61; 'a' --
  ```

## Why This Defence Fails

As with the previous blocklist defences, the core problem is the same: **SQL is a Turing-complete query language with a rich vocabulary of operators, functions, and constructs**. Any finite blocklist of characters or strings that the application filters is inherently incomplete. The attacker only needs to find one syntactically valid SQL expression that achieves the desired effect without triggering the filter.

In this case, checking for `=` eliminates only one of dozens of comparison and logic constructs. The attacker can readily substitute `LIKE`, `IN`, `BETWEEN`, `>`, `<`, `IS`, `<>`, or SQL functions — or switch to entirely different injection techniques like `UNION`-based or stacked-query injection.

## Proper Defence

The only robust defence remains **parameterized queries** (prepared statements). With parameterized queries, user input is never interpreted as part of the SQL syntax — it is always treated as a literal value. This makes all blocklist-based concerns irrelevant, because the SQL structure is fixed and the data is sent separately to the database engine.

## Summary

A defence that blocks the equals sign can be defeated by using alternative SQL comparison operators (`LIKE`, `IN`, `BETWEEN`, `IS`, `>`, `<`, `<>`), SQL functions (`LENGTH`, `MOD`, `CHAR`, `ABS`), or entirely different injection strategies (`UNION`, stacked queries). This demonstrates once again that blacklisting specific characters or keywords is fundamentally insufficient as a security control. Parameterized queries are the only reliable defence.
