# Question E: Application Security (2 points)

**Functions under consideration**
- `real_escape_string()` – typically the MySQLi (or older MySQL) function `mysqli_real_escape_string()`.
- `htmlentities()` – a PHP function that converts characters to their corresponding HTML entities.

Both are defensive‑coding utilities that mitigate two common web‑application vulnerabilities: **SQL injection** and **cross‑site scripting (XSS)**.  Below we describe the exact operation of each function and why the operation blocks the associated attack vector.

---

## 1. `real_escape_string()`

### What it does
`mysqli_real_escape_string($link, $input)` takes a **raw user‑supplied string** (`$input`) and returns a new string in which **special characters that have meaning in SQL syntax are escaped with a backslash** (`\`).  The characters that are escaped are:
- NUL (`\0`)
- Newline (`\n`)
- Carriage return (`\r`)
- Backspace (`\b`)
- Tab (`\t`)
- \x1A (Ctrl‑Z, end‑of‑file marker on Windows)
- Single quote (`'`)
- Double quote (`"`)
- Backslash itself (`\\`)

The function also takes the current character set of the connection (`$link`) into account, guaranteeing that multi‑byte characters are not split incorrectly.  The escaped string is safe to embed **directly inside a quoted SQL literal**.

### Why it prevents SQL injection
SQL injection occurs when an attacker injects syntactic SQL fragments (e.g., `' OR 1=1 --`) into a query, causing the database to execute unintended statements.  By escaping the single‑quote (`'`) and backslash characters, `real_escape_string()` ensures that any user‑provided quote is interpreted **as data**, not as a delimiter that terminates a string literal.

**Example**
```php
$user   = "O'Reilly";                     // attacker could supply "' OR 1=1 --"
$safe   = $mysqli->real_escape_string($user);
$query  = "SELECT * FROM users WHERE name='$safe'";
```
The original malicious input would become `\' OR 1=1 --` after escaping, resulting in the literal string `"' OR 1=1 --"` being compared against the column `name`.  The database therefore performs a normal equality test, not a boolean shortcut, and the injected logic never reaches the parser.

### Limitations & proper usage
- **Parameterisation is preferred**: prepared statements (`$stmt = $mysqli->prepare('SELECT … WHERE name=?')`) avoid the need for manual escaping.
- The function **only sanitises data that will be placed inside a string literal**.  Numeric values, identifiers, or parts of the query syntax must be handled differently.
- The caller must **use the same connection** (`$link`) that determines the character set; otherwise the escaping could be incorrect for multibyte encodings.

---

## 2. `htmlentities()`

### What it does
`htmlentities(string $input, int $flags = ENT_QUOTES | ENT_SUBSTITUTE, string $encoding = "UTF-8", bool $double_encode = true)` scans `$input` for characters that have a special meaning in **HTML markup** and replaces each with its corresponding **HTML entity** (e.g., `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`, `'` → `&#039;`).  The optional `ENT_QUOTES` flag converts both double and single quotes.

### Why it prevents XSS
Cross‑site scripting arises when an attacker controls a piece of data that is later rendered as **HTML** in a victim’s browser.  If the attacker can inject markup such as `<script>alert(1)</script>`, the browser will execute the script, compromising the user’s session.

By converting the characters `<`, `>`, and quotes to their entity equivalents, `htmlentities()` guarantees that the browser **interprets the supplied data as literal text**, not as markup.  The injected string is displayed verbatim, for example:
```php
$user_input = "<script>alert('XSS');</script>";
$safe = htmlentities($user_input, ENT_QUOTES, 'UTF-8');
// Output becomes: &lt;script&gt;alert(&#039;XSS&#039;);&lt;/script&gt;
```
When echoed inside an HTML page, the browser renders the escaped characters as visible text rather than executing a script, thereby neutralising the XSS attack.

### Important considerations
- **Context matters**: `htmlentities()` is appropriate when output is placed inside **HTML element content** or **attribute values**.  For JavaScript contexts, CSS, URL parameters, or JSON, other escaping functions (e.g., `json_encode`, `urlencode`) are required.
- **Character encoding**: The `$encoding` argument must match the page’s declared charset (commonly UTF‑8).  Mismatched encodings can lead to double‑encoding or failure to escape certain characters.
- **Double‑encoding**: Setting `$double_encode = false` prevents already‑escaped sequences from being escaped again, which could otherwise produce malformed output.

---

## Summary
| Function | Primary purpose | How it mitigates a specific attack |
|----------|----------------|------------------------------------|
| `real_escape_string()` | Escapes characters that are syntactically significant for SQL string literals. | Prevents an attacker from breaking out of a quoted value and injecting arbitrary SQL commands (SQL injection). |
| `htmlentities()` | Replaces characters that have special meaning in HTML with their entity equivalents. | Ensures user‑controlled data is rendered as plain text, not markup, thereby blocking script execution in the browser (XSS). |

Both functions apply **context‑specific escaping**: one for the SQL layer, the other for the HTML rendering layer.  When each is used correctly, they transform untrusted input into a safe representation that cannot alter the intended interpretation of the query or page, respectively.
