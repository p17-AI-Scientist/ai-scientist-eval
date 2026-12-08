# Question E: Application Security

## `real_escape_string()`

`real_escape_string()` (in PHP, `mysqli_real_escape_string()` / the older `mysql_real_escape_string()`) is an **SQL string-literal escaping function**. It takes a string that is intended to be placed inside a quoted SQL string literal and escapes the characters that have special meaning to the SQL parser, so the string cannot terminate the literal or alter the SQL statement.

It typically escapes:

- `\0` (NUL)
- `\n`, `\r`
- `\` (backslash)
- `'` (single quote)
- `"` (double quote)
- `\x1a` (Ctrl-Z)

For example, an input containing

```sql
' OR '1'='1
```

is converted so that the quote characters are treated as data rather than as SQL syntax. This prevents the classic SQL-injection pattern in which an attacker closes the quoted string and appends SQL code.

Important limitations, which explain why it is only a partial defense:

- It must be used with the **correct connection character set** (e.g. `mysqli_set_charset()`), because escaping is charset-dependent; a mismatch can allow multi-byte character attacks.
- It is only safe for **string literals**. It does not protect SQL identifiers (table/column names), which must be whitelisted, nor numeric contexts, where the value should be validated or cast to an integer.
- It must not be applied to data that is not going into a quoted SQL string.
- The recommended modern defense is **prepared statements with bound parameters**, which separate code from data structurally rather than relying on escaping.

So in the lab, `real_escape_string()` prevents SQL injection by neutralizing SQL metacharacters in user-supplied string values before they are embedded in a query.

## `htmlentities()`

`htmlentities()` is an **HTML output-encoding function**. It converts characters that have HTML character-entity equivalents into their corresponding entities. For example:

- `<` becomes `&lt;`
- `>` becomes `&gt;`
- `&` becomes `&amp;`
- `"` becomes `&quot;` (with the appropriate flags)

When the encoded string is later sent to the browser, the browser interprets the entities as literal text rather than as HTML markup. Thus an input such as

```html
<script>alert(1)</script>
```

is rendered as visible text instead of being executed as a script. This prevents **reflected/stored XSS** in an HTML context: the attacker cannot inject tags, event handlers, or script elements that the browser will execute.

Important limitations:

- The correct character encoding and flags should be specified, e.g. `htmlentities($s, ENT_QUOTES | ENT_HTML5, 'UTF-8')`, so that quotes are also encoded and multi-byte encodings are handled correctly.
- It is **context-specific**: HTML-escaping is appropriate for HTML body/attribute contexts, but not for JavaScript, CSS, or URL contexts, where different encoding is required.
- It is an **output** defense, applied at the point where data is written into HTML, not a substitute for input validation.

So in the lab, `htmlentities()` prevents XSS by ensuring that user-controlled data is displayed as text and cannot be parsed as HTML/JavaScript by the browser.

## Summary

| Function | Protects against | Mechanism |
|---|---|---|
| `real_escape_string()` | SQL injection | Escapes SQL metacharacters in string literals so user data cannot change the query structure |
| `htmlentities()` | XSS | Converts HTML metacharacters into entities so user data is rendered as text, not markup/script |

Both are **context-specific escaping** mechanisms: each is correct only when applied to the right context (SQL string literal vs. HTML output), and neither replaces proper structural defenses such as prepared statements and context-aware output encoding.
