# Question B.3: Defeating a Blocklist Defence Against SQL Injection

A naive defence that checks for the literal substring `' OR '` is easily defeated because **blocklist-based input validation is inherently incomplete and fragile**. The attacker only needs to find a single variant that achieves the same SQL effect while avoiding the exact checked pattern. Below are several common evasion techniques.

## 1. SQL Comments to Split the Keyword

SQL supports inline comments using `/**/` and line comments using `--`. These can be used to break up the `OR` keyword so that the exact substring `' OR '` does not appear, while the database still parses it as `OR`:

```
' O/**/R '1' = '1
```

The database's parser first removes `/**/`, yielding `' OR '1' = '1`. The application's string check never sees `' OR '` and lets the payload through. This works because the defence inspects the input *before* SQL parsing, while the SQL engine removes comments during its own parsing phase.

## 2. Case Variation

If the blocklist check is case-sensitive and only matches `' OR '` in uppercase, the attacker can use lowercase or mixed case:

```
' or '1' = '1
```

or even:

```
' oR '1' = '1
```

The string `' or '` does not match the checked substring `' OR '`, but the SQL engine treats them identically. SQL keywords are case-insensitive, so the injected logic still executes correctly.

## 3. Alternate Whitespace Characters

SQL parsers typically accept any whitespace character (spaces, tabs, line breaks, Unicode whitespace) between keywords and operands. The attacker can replace the space around `OR` with a different whitespace character:

```
' O\tOR '1' = '1       (tab character)
' O\nR '1' = '1        (line feed, split across layers)
' O%20R '1' = '1       (URL-encoded space, if decoding happens after the check)
```

If the application performs URL decoding on the input *after* checking for `' OR '`, an encoded space (`%20`) bypasses the check entirely:

```
' O%20R '1' = '1
```

The check sees `' O%20R '` (no match), but after URL decoding, the database receives `' OR '1' = '1`.

## 4. Alternative Injection Techniques Entirely

Rather than trying to bypass the check on `' OR '`, the attacker can use entirely different SQL injection techniques that do not require the `OR` keyword:

- **UNION-based injection**: `' UNION SELECT username, password FROM users --`
  This completely bypasses the `WHERE` clause and extracts data from other tables. No `' OR '` is involved.

- **Boolean blind injection**: `' AND SUBSTRING(username,1,1) = 'a' --`
  Uses conditional logic based on substring extraction rather than `OR`.

- **Stacked queries**: `'; DROP TABLE users; --`
  The semicolon terminates the first query and starts a new, destructive one.

- **Different tautologies**: `' AND '1' = '1`
  If the check only targets `OR`, using `AND` with a tautology or other conditions may succeed depending on context.

- **NULL comparisons**: `' OR NULL = NULL --`
  Exploits the three-valued logic of SQL (`NULL = NULL` evaluates to `UNKNOWN`, which can be used strategically).

## Why Blocklist Defences Fail in General

The fundamental problem is that SQL has a **large, composable syntax** and there are **infinitely many ways** to achieve equivalent SQL effects. Any finite blocklist will inevitably miss at least one variant. The defence creates a false sense of security while remaining trivially bypassable.

## Proper Defence

The only robust defence against SQL injection is to **never interpolate user input into SQL query strings**. Instead, use:

- **Parameterized queries** (prepared statements): The database driver sends the query structure and the data separately, making interpretation of data as code impossible.
- **Stored procedures with parameter binding**: Similar separation of code and data.
- **ORM frameworks**: Object-relational mappers typically handle parameterization automatically.

These approaches eliminate the ambiguity between code and data, rendering blocklist-based evasion irrelevant.

## Summary

The server's defence checking for `' OR '` can be defeated by: (1) splitting the keyword with SQL comments (`O/**/R`), (2) using case variants (`or`, `oR`), (3) encoding or alternate whitespace, and (4) using entirely different injection techniques such as `UNION`-based or stacked-query injection. This demonstrates why blocklist-based input validation is fundamentally inadequate as a security control, and why parameterized queries are the only reliable defence.
