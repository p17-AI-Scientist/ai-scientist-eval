# Question E – Application Security (2 points)

## `mysqli::real_escape_string()` (or `mysql_real_escape_string()`)

**Purpose** – Sanitise data that will be interpolated into an **SQL query** string before it is sent to the database server.

### Mechanism
1. The function receives two pieces of information:
   * the database connection (which knows the character set in use),
   * the raw user‑supplied string.
2. It scans the input for characters that have a special meaning in SQL syntax, most importantly the **single‑quote (`'`)**, **double‑quote (`"`)**, **backslash (`\\`)**, **NUL byte**, **newline**, **carriage‑return**, and **Control‑Z** (on Windows).
3. Each of those characters is **escaped** by prefixing it with a backslash (or by using the appropriate escape sequence for the server’s SQL mode). For example:
   ```php
   $unsafe = "O'Reilly";               // user input
   $safe   = $db->real_escape_string($unsafe);
   // $safe becomes "O\\'Reilly"
   ```
4. The escaped string is then safe to embed inside a literal constant in an SQL statement because the database will interpret the backslash‑escaped characters as literal data rather than as delimiter tokens.

### Why it mitigates **SQL Injection**
SQL injection occurs when an attacker injects SQL control characters (e.g., a stray `'` followed by `OR 1=1`) that cause the parser to reinterpret the intended query structure. By escaping every occurrence of those control characters, the attacker’s payload is transformed into ordinary data; the database no longer sees a closing quote or an injected keyword, so the original query logic remains intact.

**Limitations** – The function does not protect against logic errors such as using the user input to construct table or column names, nor does it replace the best practice of using **prepared statements** with bound parameters. It is, however, sufficient for the lab’s demonstration of manual escaping.

---

## `htmlentities()`

**Purpose** – Encode characters that have special meaning in **HTML** (or XHTML) so that the browser displays them as literal text rather than interpreting them as markup or script.

### Mechanism
1. The function receives a raw string, typically coming from a form field that a user can manipulate.
2. It maps every character that is part of the HTML character set and that could affect page rendering to its corresponding **HTML entity** (e.g., `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`, `'` → `&#039;`).
3. The conversion can be limited to a particular character set (commonly `UTF‑8`) and can optionally convert all applicable characters, not just the minimal set.
4. The returned string is written back to the page, for example:
   ```php
   $unsafe = "<script>alert('XSS');</script>";
   echo htmlentities($unsafe, ENT_QUOTES, 'UTF-8');
   // Output: &lt;script&gt;alert(&#039;XSS&#039;);&lt;/script&gt;
   ```

### Why it mitigates **Cross‑Site Scripting (XSS)**
XSS attacks rely on the browser interpreting user‑supplied data as executable markup or script. By converting `<`, `>`, `&`, quotes, and other special characters into their entity equivalents, the browser renders the characters **as text**. Consequently, any embedded `<script>` tags, event handlers, or malicious attributes are neutralised because they never become part of the DOM’s executable code.

**Important note** – `htmlentities()` must be applied **at output time**, not when the data is stored, to preserve the original information while ensuring safe rendering. Also, the correct character set (`UTF‑8`) must be specified; otherwise, multibyte characters could be mis‑interpreted and lead to bypasses.

---

## Summary
| Function | Primary Protection | How it works |
|----------|--------------------|--------------|
| `real_escape_string()` | **SQL injection** | Escapes SQL‑control characters (quotes, backslashes, NUL, etc.) so they are treated as literal data in a query string. |
| `htmlentities()` | **Cross‑site scripting (XSS)** | Converts characters with HTML significance (`<`, `>`, `&`, quotes, …) to their entity forms, preventing the browser from interpreting them as markup or script. |

Both functions transform potentially dangerous input into a safe representation before it reaches the respective interpreter (SQL parser or HTML renderer), thereby preserving the intended logic of the application while blocking the specific class of attacks.
