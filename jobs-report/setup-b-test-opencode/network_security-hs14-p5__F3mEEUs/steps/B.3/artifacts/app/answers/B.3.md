# Answer to Question B.3: Bypassing Naive SQL Injection Filters

## The Defence

The server performs a naive black-list check: it rejects any input containing the literal substring `' OR '` (single quote, space, the letters OR, space, single quote). The intention is to block the classic `' OR '1'='1` payload.

## How the Defence Can Be Defeated

This defence is trivially defeated because **black-list filtering is inherently incomplete**. An attacker only needs to find *one* alternative payload that achieves the same effect without containing the blocked substring. There are numerous bypass techniques:

---

### 1. Case Insensitivity

Many applications perform case-insensitive comparisons, but even if they do, the attacker can use **case variation** on the SQL operator itself. While `' oR '` or `' Or '` might still be caught if the comparison is case-insensitive, the more critical issue is that the SQL standard allows **multiple whitespace characters**, and SQL operators have alternative forms.

### 2. Alternative Whitespace Characters

The defence blocks `' OR '` with a space on either side. However, SQL accepts many whitespace characters between tokens, including:

- **Tab character:** `'\tOR\t'`
- **Newline:** `'\nOR\n'`
- **Carriage return:** `'\rOR\r'`
- **Multiple spaces:** `' OR  '1'='1` (note: this still contains `' OR '`, so it would be caught — but it shows the fragility)

Using a tab character, for example, the payload becomes:

```
'	OR	'1'='1
```

This contains a tab (Unicode U+0009) instead of a space (U+0020), so the substring `' OR '` (with spaces) is **not present**, and the filter fails to detect it. The SQL parser, however, treats tabs as valid whitespace and executes the query correctly.

### 3. Comment-Based Injection (No OR Needed at All)

The attacker does not even need the `OR` operator. They can use SQL **comments** to neutralise the rest of the query:

```
'--
```

If the application builds the query as:

```sql
SELECT * FROM users WHERE username = '<input>' AND password = '<input2>'
```

Then supplying `'--` as the username produces:

```sql
SELECT * FROM users WHERE username = '--' AND password = '<input2>'
```

The `--` is a SQL comment delimiter. Everything after it (including `AND password = '...'`) is ignored by the SQL parser. The query effectively becomes:

```sql
SELECT * FROM users WHERE username = ''
```

If the `username` field happens to match a record (e.g., an empty string, or if the attacker can further manipulate the context), authentication is bypassed. In some contexts, this alone grants access.

A more powerful variant:

```
' OR 1=1 --
```

If the filter blocks `' OR '`, the attacker can remove the spaces or quotes to get around it:

```
' OR 1=1 --
```

This contains `' OR ` but **not** `' OR '` (no trailing single quote and space after OR) — the filter specifically checks for the substring `' OR '` with a space *after* the R. The payload `' OR 1=1 --` has a digit `1` after the space, not another single quote, so the exact substring `' OR '` is **not present**. The SQL, however, still works: `1=1` is still a tautology.

### 4. Hexadecimal or Unicode Encoding

Many databases accept hexadecimal or Unicode representations of characters. For instance:

- **Hex encoding:** `0x27` is the hex code for `'`, and the attacker could encode the entire payload.
- **Unicode encoding:** Depending on the database and driver, the attacker might supply `%27` (URL-encoded) or `\x27` (MySQL hex literal) for the single quote.

If the filter is applied **before** URL decoding or character set conversion, the encoded payload bypasses it.

### 5. Second-Order SQL Injection

The attacker can store a payload in a different field (e.g., the password field, a profile field, or any other input field) that is not checked for the `' OR '` substring. Later, when the application retrieves and **uses** that stored value in a SQL query, the injection executes. The filter was never applied to the relevant context.

### 6. Blind SQL Injection Techniques

Even if the application hides errors and does not return visible data, the attacker can use **time-based blind injection**. Instead of `' OR '1'='1`, the attacker might use a database-specific function that causes a delay, such as:

- **MySQL:** `SLEEP(5)` — e.g., `' AND (SELECT SLEEP(5)) --`
- **PostgreSQL:** `pg_sleep(5)` — e.g., `' AND (SELECT pg_sleep(5)) --`
- **SQL Server:** `WAITFOR DELAY '00:00:05'` — e.g., `'; WAITFOR DELAY '00:00:05' --`

These payloads do not contain the substring `' OR '` and therefore pass the filter, yet they still allow the attacker to extract data bit by bit by observing response times.

---

## Why Black-List Filtering Fundamentally Fails

The core reason these defences can be defeated is a **combinatorial explosion**:

- The attacker has a finite set of goals (authenticate, extract data, modify records, execute admin commands).
- The defender must enumerate **every possible encoding, whitespace variant, comment style, and syntactic construction** that achieves any of those goals.
- SQL has numerous features (comments, binary operators, functions, procedural extensions, different SQL dialects) that make exhaustive blacklisting impossible.
- Any filter can be circumvented by at least one variant (whitespace, encoding, case, comments, logical equivalence).

This is a well-known principle in security: **black-list filtering for input validation is fundamentally unreliable**. The correct approach is **parameterised queries** (prepared statements), which handle all of the above cases automatically, because the database driver separates code from data at the protocol level.

---

## Conclusion

A filter that simply checks for the literal substring `' OR '` is defeated by the payload `' OR 1=1 --`, which replaces the trailing `' ` with `1=1 --` — a syntactically valid and logically equivalent tautology that the SQL parser executes but the substring filter does not match. Even more broadly, tabs instead of spaces, SQL comments without `OR` at all, encoded payloads, and second-order injection all bypass this defence. This demonstrates why black-list filtering is an insecure defence-in-depth measure, and why parameterised queries are the only reliable solution.
