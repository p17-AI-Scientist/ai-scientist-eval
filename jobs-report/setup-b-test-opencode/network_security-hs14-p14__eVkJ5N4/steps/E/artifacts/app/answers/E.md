# Question E: Application Security — `real_escape_string()` and `htmlentities()`

## 1. `real_escape_string()` — Preventing SQL Injection

### What it does

`real_escape_string()` is a **PHP function** (specifically, `mysqli::real_escape_string()` or `mysql_real_escape_string()` in the deprecated `mysql` extension) that **escapes special characters** in a string so that the string can be safely used within an **SQL query**.

It prepends a **backslash** (`\`) before characters that have special meaning in SQL syntax, thereby neutralizing their ability to alter the intended structure of the SQL statement.

### Characters escaped

The function escapes the following characters (and possibly others depending on the character set):

| Character | Meaning in SQL | Escaped as |
|---|---|---|
| `'` (single quote) | String delimiter — can be used to break out of a string literal in a SQL query | `\'` |
| `"` (double quote) | String delimiter (in some SQL modes) | `\"` |
| `\` (backslash) | Escape character itself | `\\` |
| `\0` (NUL / ASCII 0) | String terminator in C-based implementations | `\0` |
| `\n` (newline) | Line break | `\n` |
| `\r` (carriage return) | Carriage return | `\r` |
| `\x1a` (Z of the alphabet, ASCII 26) | Historically used as EOF indicator | `\x1a` |
| `%` and `_` | Wildcard characters in SQL `LIKE` patterns | `\%`, `\_` |

### How it prevents SQL injection

SQL injection occurs when an attacker supplies **malicious input** that is directly concatenated into an SQL query string, causing the database to execute unintended commands.

**Vulnerable example (no escaping):**
```php
// User input: $username = "admin' OR '1'='1"
$query = "SELECT * FROM users WHERE username = '" . $username . "' AND password = '" . $password . "'";
// Resulting query:
// SELECT * FROM users WHERE username = 'admin' OR '1'='1' AND password = '...'
// This returns all rows — the attacker bypassed authentication!
```

**With `real_escape_string()`:**
```php
$safe_username = mysqli_real_escape_string($conn, $username);
// Input "admin' OR '1'='1" becomes: "admin\' OR \'1\'=\'1"
$query = "SELECT * FROM users WHERE username = '" . $safe_username . "' AND password = '" . $safe_password . "'";
// Resulting query:
// SELECT * FROM users WHERE username = 'admin\' OR \'1\'=\'1' AND password = '...'
// The escaped quotes are treated as literal characters — the query looks for a username containing literal backslash-escaped quotes, which likely does not exist. Authentication is safely denied.
```

### Key characteristics

- **Character-set aware**: In modern usage (`mysqli::real_escape_string()`), the function uses the connection's **character set** to correctly encode multi-byte characters, preventing character-set-based injection attacks.
- **Connection-dependent**: It requires an active database connection (`mysqli`) to determine the correct character set.
- **Not a complete defense**: While it mitigates SQL injection in **prepared query-style** usage (string interpolation into SQL), **prepared statements with parameterized queries** (`mysqli_prepare()` / PDO with bound parameters) are the **preferred and more robust** defense against SQL injection, as they separate code from data at the protocol level rather than relying on escaping.

---

## 2. `htmlentities()` — Preventing Cross-Site Scripting (XSS)

### What it does

`htmlentities()` is a **PHP function** that converts **all applicable characters** in a string to their corresponding **HTML entities**. It transforms special characters that have meaning in HTML into their safe, non-executable text representations.

When used with the default `ENT_QUOTES` flag, it converts both **double quotes** and **single quotes** (in addition to all other HTML-special characters).

### Characters converted

The function maps characters to their HTML entity equivalents:

| Original character | HTML entity |
|---|---|
| `&` (ampersand) | `&amp;` |
| `"` (double quote) | `&quot;` |
| `'` (single quote) | `&#039;` |
| `<` (less than) | `&lt;` |
| `>` (greater than) | `&gt;` |

It also handles all characters outside the ASCII printable range, converting them to numeric character references (e.g., `é` → `&#233;`).

### How it prevents XSS

Cross-Site Scripting (XSS) occurs when an attacker injects **malicious scripts** (typically JavaScript) into a web page that is then executed in the browser of another user who views the page.

**Vulnerable example (no encoding):**
```php
// User input: $comment = '<script>alert("XSS")</script>'
echo '<div>' . $comment . '</div>';
// Browser receives: <div><script>alert("XSS")</script></div>
// The <script> tag is interpreted as HTML, and the JavaScript alert executes.
```

**With `htmlentities()`:**
```php
$safe_comment = htmlentities($comment, ENT_QUOTES, 'UTF-8');
// Input "<script>alert("XSS")</script>" becomes:
// "&lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;"
echo '<div>' . $safe_comment . '</div>';
// Browser receives: <div>&lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;</div>
// The browser renders the entities as plain text: <script>alert("XSS")</script>
// No script executes — the attacker's injection is rendered harmless.
```

### Key characteristics

- **Context-appropriate**: `htmlentities()` encodes for **HTML output context**. It converts `<`, `>`, `&`, and quotes — all of which have special meaning in HTML markup.
- **`ENT_QUOTES` flag**: Using this flag ensures both single and double quotes are encoded, which is critical because many HTML attributes can be delimited by either type of quote (e.g., `onclick='...'` or `onclick="..."`).
- **Character encoding matters**: The third parameter (default `'UTF-8'`) specifies the character encoding. Using the correct encoding prevents **encoding-based XSS bypasses** where attackers use multi-byte sequences to trick the browser into misinterpreting input.
- **Not a complete defense for all contexts**: `htmlentities()` is designed for the **HTML body context**. For other contexts, different encoding is needed:
  - **HTML attributes**: Requires encoding plus quoting the attribute value.
  - **JavaScript contexts** (inside `<script>` tags): Requires **JavaScript string encoding**, not HTML encoding.
  - **URL contexts**: Requires **URL encoding** (`urlencode()`).
  - For comprehensive protection, **output encoding should match the rendering context**, and frameworks that implement context-aware auto-escaping (e.g., Twig, Django templates) are generally preferred.

---

## Summary Comparison

| Function | Purpose | Target Attack | Mechanism |
|---|---|---|---|
| `real_escape_string()` | Escape special characters for SQL queries | **SQL Injection** | Adds backslashes before SQL metacharacters (`'`, `"`, `\`, etc.) so user input cannot break out of string literals in SQL |
| `htmlentities()` | Convert characters to HTML entities | **Cross-Site Scripting (XSS)** | Replaces `<`, `>`, `&`, `"` with `&lt;`, `&gt;`, `&amp;`, `&quot;` so the browser renders them as text, not executable markup |

Both functions provide **input sanitization** at the application level, transforming malicious input into safe, inert representations. While effective in many scenarios, the modern best practice is to use **parameterized queries** for SQL protection and **context-aware auto-escaping frameworks** for XSS protection, as these approaches are less error-prone and harder to bypass.
