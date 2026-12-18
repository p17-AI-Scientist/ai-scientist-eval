# Question E: Application Security (2 points)

**Functions in the lab**
- `real_escape_string()` – used to mitigate **SQL injection**.
- `htmlentities()` – used to mitigate **cross‑site scripting (XSS)**.

---

## 1. `real_escape_string()`

### What it does
`real_escape_string()` (commonly the method `mysqli::real_escape_string()` in PHP) takes an input string and returns a new string in which **all characters that have a special meaning in SQL syntax are escaped** by preceding them with a backslash (`\`).  The characters that are escaped typically include:

| Character | Escaped representation |
|-----------|------------------------|
| NUL (`\0`) | `\\0` |
| Newline (`\n`) | `\\n` |
| Carriage return (`\r`) | `\\r` |
| Backspace (`\b`) | `\\b` |
| Tab (`\t`) | `\\t` |
| Z‑byte (`\x1a`) | `\\Z` |
| Single quote (`'`) | `\\'` |
| Double quote (`"`) | `\\"` |
| Backslash (`\\`) | `\\\\` |

### Why it prevents SQL injection
SQL injection occurs when an attacker injects syntactically meaningful characters (most commonly a **single quote `'`**) into a query string so that the database interpreter concatenates attacker‑controlled SQL code with the intended statement.  By escaping those characters, the function forces the database to treat them as **literal data** rather than as part of the SQL language.

**Example**
```php
$user_input = "O'Reilly";                     // attacker‑controlled value
$safe = $db->real_escape_string($user_input);
$query = "SELECT * FROM users WHERE name='$safe'";
```
- Without escaping: the query becomes `SELECT * FROM users WHERE name='O'Reilly'`, which prematurely closes the string literal and could allow injection of additional clauses.
- After escaping: `$safe` becomes `O\'Reilly`, so the final query is `SELECT * FROM users WHERE name='O\'Reilly'`.  The database sees the backslash‑escaped quote as part of the string value, preserving the intended semantics and preventing arbitrary SQL code execution.

### Limitations / proper usage
- The function must be called **with a live database connection** because the escaping rules can depend on the character set in use.
- It only protects the **values**, not the **structure** of the query; therefore developers should still use **prepared statements** or **parameterised queries** for the strongest guarantee.
- It does not address other injection vectors (e.g., **UNION‑based** or **boolean‑based** attacks that manipulate the query logic without special characters).

---

## 2. `htmlentities()`

### What it does
`htmlentities()` (a PHP function) converts **all applicable characters** in a string to their corresponding **HTML entity** representations.  For example:
- `<` becomes `&lt;`
- `>` becomes `&gt;`
- `&` becomes `&amp;`
- `"` becomes `&quot;`
- `'` (if the flag `ENT_QUOTES` is used) becomes `&#039;`
- Non‑ASCII characters can be converted to numeric entities (e.g., `é` → `&eacute;` or `&#233;`).

The function takes optional parameters to specify the **character encoding** (e.g., `UTF‑8`) and which **quote style** to convert.

### Why it prevents XSS
Cross‑site scripting attacks rely on injecting **HTML markup or JavaScript** into a page that the browser will interpret and execute.  When user‑supplied data is directly echoed into the HTML output, characters such as `<`, `>`, and `"` can introduce new tags or attribute values.

By converting these characters to their entity equivalents, `htmlentities()` ensures that the browser renders them **as literal text** rather than parsing them as markup.  Consequently, any malicious script payload becomes inert.

**Example**
```php
$comment = "<script>alert('XSS');</script>";
$safe = htmlentities($comment, ENT_QUOTES, 'UTF-8');
echo "<p>$safe</p>";
```
- Without conversion, the browser would execute the `<script>` tag and display an alert.
- After conversion, `$safe` contains `&lt;script&gt;alert(&#039;XSS&#039;);&lt;/script&gt;`. The page shows the literal string `<script>alert('XSS');</script>` inside the paragraph, and no script runs.

### Limitations / proper usage
- `htmlentities()` must be applied **at the point of output (the view layer)**, not when data is stored in the database, to avoid double‑encoding issues.
- It does **not** protect against injection in contexts other than HTML (e.g., JavaScript strings, CSS, URL parameters). For those contexts, specialised escaping functions (e.g., `json_encode` for JavaScript) are needed.
- Using the correct **charset** (UTF‑8) is essential; otherwise characters may be mis‑interpreted, potentially opening a bypass.

---

## Conclusion
- `real_escape_string()` sanitises a value for inclusion in an **SQL statement** by escaping characters that could alter the query’s syntax, thus defending against SQL injection.
- `htmlentities()` sanitises a value for inclusion in an **HTML document** by converting special characters to entity references, thereby preventing the browser from interpreting injected markup or script and protecting against XSS.

Both functions are defensive transformations applied **at the appropriate boundary** (SQL query construction for `real_escape_string()`, HTML output for `htmlentities()`) and are essential building blocks in a layered security approach for web applications.
