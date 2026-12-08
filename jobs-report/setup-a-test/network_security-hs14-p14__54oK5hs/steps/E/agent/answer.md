# Question E

Both functions are **output/input encoding** defenses: instead of trying to detect "bad" input, they transform characters that are meaningful to a downstream interpreter so that attacker-controlled data is treated as **data**, not as **code**.

## `real_escape_string()` — defense against SQL injection

`real_escape_string()` (e.g. PHP's `mysqli_real_escape_string()`) escapes special characters in a string so it can be safely placed **inside a quoted SQL string literal**. It takes the database connection (and thus the connection character set) into account and prepends a backslash to the characters that are special to the SQL string parser, namely:

- the null byte `\x00`
- newline `\n` and carriage return `\r`
- backslash `\`
- the quote characters `'` and `"`
- `\x1a` (Ctrl-Z)

**Why this stops SQL injection:** An injection works by supplying a quote that terminates the application's string literal and lets the attacker append their own SQL, e.g. input `' OR '1'='1` turns the query into `... WHERE name = '' OR '1'='1'`. After escaping, the quote becomes `\'`, so it no longer closes the literal; the whole injected text remains a literal part of the string value and is never parsed as SQL syntax. The crafted characters are neutralised as data.

**Important limitations (which is why prepared statements are preferred):**

- It only protects values placed **inside quoted string literals**. It does **not** protect numeric contexts (`... WHERE id = $x`), identifiers (table/column names), or `LIKE` patterns.
- It is charset-dependent: it must be given the real connection and the connection charset must match, otherwise multi-byte charset attacks (e.g. GBK) can still smuggle a quote.
- Escaping is a *mitigation at the point of insertion*; parameterised queries/prepared statements are the robust fix because code and data are separated structurally.

## `htmlentities()` — defense against XSS

`htmlentities()` is an **HTML output-encoding** function in PHP: it converts characters that have HTML entity equivalents into those entities. For example, with the appropriate flags (`ENT_QUOTES`, `UTF-8`):

- `<` → `&lt;`
- `>` → `&gt;`
- `&` → `&amp;`
- `"` → `&quot;`
- `'` → `&#039;`

**Why this stops XSS:** A reflected/stored XSS works by getting the browser to interpret attacker data as markup, e.g. the input `<script>alert(1)</script>` echoed into the page would execute. After `htmlentities()`, that data is emitted as `&lt;script&gt;alert(1)&lt;/script&gt;`, which the browser parses as **text characters**, not as a tag, and therefore displays it instead of executing it. The attacker's data can no longer introduce executable markup or script into the document.

**Important limitations:**

- It is correct only for the **HTML body context** (and, with `ENT_QUOTES`, for quoted HTML attribute values). Data inserted into other contexts — JavaScript, CSS, URL/`href` values, unquoted attributes — needs the corresponding context-specific encoding; HTML-entity encoding alone may be insufficient there.
- It must be given the correct charset and flags; otherwise it may mis-encode and leave gaps.
- As with escaping, the robust design is to encode at the point of output for the exact context, ideally combined with a Content-Security-Policy and input validation.

**Summary:** `real_escape_string()` neutralises SQL metacharacters (quotes, backslash, etc.) so injected input cannot break out of a quoted SQL literal, preventing SQL injection; `htmlentities()` converts HTML metacharacters (`<`, `>`, `&`, quotes) into entities so injected input is rendered as text rather than markup, preventing XSS. Both work by **encoding for the target interpreter** rather than by blocklisting input, and each is valid only in its own context.
