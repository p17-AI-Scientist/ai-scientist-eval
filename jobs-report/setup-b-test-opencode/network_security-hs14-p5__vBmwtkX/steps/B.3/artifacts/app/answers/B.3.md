# Defeating a Blacklist Defence: Bypassing a `' OR '` Check

## The Defence

The server inspects user input for the literal substring `' OR '` (a single quote, two spaces, uppercase `OR`, two spaces, single quote) and rejects the input if found. This is a **blacklist-based** (signature-based) defence, and it is fundamentally weak. There are multiple ways to defeat it.

## Bypass Techniques

### 1. Case Variation — `or` instead of `OR`

The filter matches exactly the uppercase string `' OR '`. SQL is **case-insensitive** for keywords. An attacker can simply use lowercase (or any mix of upper/lower case):

```
' or '1' = '1
```

The filter `' OR '` is absent, yet the resulting query is functionally identical. A proper defence would need to perform a **case-insensitive** match (e.g., using `.lower()` or a case-insensitive regex), which still only pushes the problem one step deeper.

### 2. Whitespace Variation

SQL treats **any amount of whitespace** — spaces, tabs (`\t`), newlines (`\n`, `\r`), or a combination — as valid delimiters between tokens. The filter checks only for `' OR '` with exactly one space on each side. An attacker can vary the whitespace:

```
'    OR    '1' = '1      -- multiple spaces
'\tOR\t'1' = '1         -- tabs
'\nOR\n'1' = '1         -- newlines
```

All of these produce the same effective SQL: a string literal terminated by `'`, followed by the keyword `OR`, followed by another string literal starting with `'`. The filter `' OR '` does not match any of these.

### 3. Comment-Based Obfuscation

Many SQL engines allow inline comments delimited by `/* ... */` or `--`. These comments are stripped by the parser **after** the initial lexical analysis but the resulting SQL is still semantically valid. If the blacklist is applied to the input **before** the SQL engine processes comments, the attacker can hide part of the payload:

```
'/**/OR/**/'1' = '1
```

If the filter checks only for `' OR '` (with spaces), it will not match `'/**/OR/**/'` because the filter's spaces are replaced by `/**/`. The SQL engine, however, strips the comments and evaluates the query identically to the original attack.

### 4. URL Encoding / Double Encoding

If the filter operates on the raw HTTP request body (before URL decoding), or only applies a single pass of decoding, the attacker can encode the problematic characters:

```
%27%20OR%20%271%27%20%3D%20%271
```

or double-encode them:

```
%2527%2520OR%2520%25271%2527%2520%253D%2520%25271
```

If the application decodes once before the filter and then again when building the query, or if the filter runs on the undecoded data, the payload passes through undetected.

### 5. Alternative SQL Syntax

Some SQL engines support alternative quoting or expression forms:

- **Character codes / `CHAR()` function:** `' || CHAR(79,82) || '1' = '1`
  (where `CHAR(79,82)` produces `OR` without the literal substring `OR` in the source.)
- **Hex encoding:** In MySQL, `'x27x20ORx20x27'` can represent the same payload in certain contexts.

### 6. Using Boolean Logic Equivalents

Instead of `OR`, an attacker can exploit other logical constructs. For instance, if the query is checking for a single column, `OR` may not even be necessary — using `LIKE` with wildcard, or using functions like `IF()`, `CASE`, or `SLEEP()` for blind injection avoids the substring entirely.

## Why the Defence Is Fundamentally Broken

The attack surface for SQL injection is **infinite**, while the blacklist is **finite**. An attacker can manipulate:

- **Casing** of every character
- **Whitespace** characters (space, tab, newline, carriage return, and various Unicode space characters)
- **Encoding** (URL, hex, octal, Unicode escapes)
- **Comment syntax**
- **Alternative SQL keywords and functions** that achieve the same logical effect
- **Character encoding transformations** (e.g., multi-byte sequences that decode to the target bytes)

No finite blacklist can cover all these permutations. The only reliable defence is **parameterized queries (prepared statements)**, which separate query structure from data at the protocol level, making it impossible for input to ever be interpreted as SQL code regardless of its content.

## Conclusion

The `' OR '` blacklist is trivially defeated by minor syntactic variations — case changes (`' or '`), whitespace variation (`'\tOR\t'`), comment insertion (`'/**/OR/**/'`), or encoding tricks. This demonstrates the fundamental weakness of signature-based (blacklist) input validation against SQL injection: it is a game of cat-and-mouse where the attacker holds the advantage, since the space of possible bypasses is unbounded while the defence space is finite.
