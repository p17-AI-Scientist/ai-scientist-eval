# Question E – Application Security (2 points)

## What the two functions do

### `real_escape_string()`

* **Purpose:** Sanitises data that will be interpolated into an **SQL query**.
* **How it works:**
  1. It scans the input string for characters that have a special meaning in SQL – most notably the **single‑quote (`'`)**, double‑quote (`"`), backslash (`\\`), NUL byte, and sometimes the **NULL character**.
  2. Each of those characters is **escaped** by prefixing it with a backslash (or by doubling the quote, depending on the DB driver).  For example:
     ```
     O'Reilly   →   O\'Reilly
     "quote"   →   \"quote\"
     ```
  3. The resulting string can be concatenated safely into a statement such as:
     ```sql
     SELECT * FROM users WHERE name = 'O\'Reilly';
     ```
     The database interprets the back‑slashed quote as a literal character rather than as a delimiter, so the query’s syntax remains intact.
* **Security effect:** By neutralising the characters that attackers use to **break out of the string literal** and inject additional SQL, the function **prevents classic SQL‑Injection** attacks.  It does **not** protect against logic errors (e.g., using the wrong query) or other injection vectors such as **UNION‑based** attacks that rely on legitimate syntax.

### `htmlentities()`

* **Purpose:** Sanitises data that will be rendered inside an **HTML document** to prevent **Cross‑Site Scripting (XSS)**.
* **How it works:**
  1. It converts characters that have special meaning in HTML (such as `&`, `<`, `>`, `"`, and `'`) into their corresponding **HTML entities**:
     ```
     &  →  &amp;
     <  →  &lt;
     >  →  &gt;
     " →  &quot;
     '  →  &#039;   (or &apos; in HTML5)
     ```
  2. Any embedded script tags or event‑handler attributes therefore become harmless literal text because the angle brackets are no longer interpreted as markup.
  3. When the string is later echoed into a page, the browser displays the characters exactly as they appear, not as executable HTML/JavaScript.
* **Security effect:** By **encoding** the characters that could start a tag or attribute, `htmlentities()` **breaks the HTML/JavaScript syntax** an attacker would need to inject malicious scripts, thereby **mitigating XSS** attacks.

## Why both are needed

* **SQL injection** attacks target the **database layer**; they are prevented by escaping characters that affect SQL syntax (`real_escape_string`).
* **XSS** attacks target the **client‑side rendering layer**; they are prevented by encoding characters that affect HTML markup (`htmlentities`).
* Using the wrong function for a given context provides no protection – e.g., applying `htmlentities()` to a SQL query does not escape quotes for the database, and applying `real_escape_string()` to HTML output leaves `<script>` tags functional.

---

*Both functions are defensive measures that work **only when the output is correctly matched to the context** (SQL vs. HTML).  They are part of the broader “output‑encoding” strategy for secure web applications.*