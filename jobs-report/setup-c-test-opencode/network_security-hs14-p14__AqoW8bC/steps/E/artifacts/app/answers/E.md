# Question E – Application Security (2 points)

**Functions:** `real_escape_string()` (commonly `mysqli_real_escape_string()`) and `htmlentities()`

---

## 1. `real_escape_string()`

*Purpose*: Prevent **SQL‑injection** by escaping characters that have a special meaning inside an SQL string literal.

### How it works
1. **Character set awareness** – The function uses the current connection’s character set to determine which byte sequences need escaping, ensuring that multi‑byte characters are not split.
2. **Escapes the following characters** (for MySQL’s default mode):
   - NUL (`\0`) → `\0`
   - Newline (`\n`) → `\n`
   - Carriage return (`\r`) → `\r`
   - Backslash (`\\`) → `\\\\`
   - Single quote (`'`) → `\\'`
   - Double quote (`"`) → `\\"`
   - Control‑Z (ASCII 26, end‑of‑file) → `\\Z`
3. The escaped string is then safe to embed **inside single‑quoted** (`'…'`) or double‑quoted (`"…"`) SQL literals because any attempt to terminate the literal or inject additional SQL commands is neutralised.

### Example
```php
$user_input = "O'Reilly";                // malicious input could be: "' OR 1=1 --"
$safe = $mysqli->real_escape_string($user_input);
$query = "SELECT * FROM users WHERE name = '$safe'";
```
The resulting query becomes:
```
SELECT * FROM users WHERE name = 'O\'Reilly'
```
The injected quote is escaped, so the database interprets the value as a literal string rather than as SQL syntax.

### Reasoning for security
- **Integrity of the query structure** – By escaping meta‑characters, the attacker cannot close the string literal early or append additional clauses.
- **Compatibility with prepared statements** – While `real_escape_string()` is a legacy mitigation, it still guarantees that a plain string will not break the query when concatenated.

---

## 2. `htmlentities()`

*Purpose*: Prevent **Cross‑Site Scripting (XSS)** by converting characters that have special meaning in HTML into their corresponding HTML entities.

### How it works
1. **Transforms characters** such as:
   - `<` → `&lt;`
   - `>` → `&gt;`
   - `&` → `&amp;`
   - `"` → `&quot;`
   - `'` → `&#039;` (optional, depending on flags)
2. The function can be called with a specific **character set** (e.g., `UTF‑8`) and **flags** (`ENT_QUOTES`, `ENT_SUBSTITUTE`, etc.) to control how quotes are handled and how invalid byte sequences are treated.
3. The output string is safe to embed **directly into an HTML document** because the browser will render the entity text rather than interpreting it as markup or script.

### Example
```php
$user_comment = "<script>alert('XSS');</script>";
$safe_comment = htmlentities($user_comment, ENT_QUOTES, 'UTF-8');
echo "<p>$safe_comment</p>";
```
The rendered HTML becomes:
```html
<p>&lt;script&gt;alert(&#039;XSS&#039;);&lt;/script&gt;</p>
```
The browser displays the literal characters `<script>` … `</script>` instead of executing the JavaScript.

### Reasoning for security
- **Neutralises markup** – By encoding the delimiters `<` and `>` the browser cannot interpret the user‑supplied text as an HTML tag.
- **Prevents attribute injection** – Encoding quotes (`"` and `'`) stops an attacker from breaking out of attribute values.
- **Preserves intended display** – The user’s content is shown exactly as entered, but without any executable side effects.

---

## 3. Summary of the two defenses
| Function | Primary threat mitigated | Mechanism | Typical use‑case in the lab |
|----------|--------------------------|-----------|----------------------------|
| `real_escape_string()` | **SQL injection** | Escapes characters that could terminate or alter an SQL string literal; aware of connection charset. | Sanitising user input before concatenating it into MySQL queries when prepared statements are not used. |
| `htmlentities()` | **Cross‑site scripting (XSS)** | Converts characters with HTML significance (`<`, `>`, `&`, quotes) to safe entity representations. | Rendering user‑provided data (e.g., comments, form fields) inside HTML pages to ensure the browser does not execute injected scripts. |

Both functions operate on *different layers* of the application stack: `real_escape_string()` secures the **database layer**, while `htmlentities()` secures the **presentation layer**. Using them together (or, preferably, using prepared statements + proper output encoding) creates a defense‑in‑depth approach against injection attacks.
