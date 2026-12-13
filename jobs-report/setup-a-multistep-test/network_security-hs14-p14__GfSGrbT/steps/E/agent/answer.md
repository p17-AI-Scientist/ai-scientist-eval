## E – What `real_escape_string()` and `htmlentities()` do  

Both functions are **output‑encoding** utilities that transform potentially dangerous user‑supplied data into a safe representation before the data is sent to a downstream interpreter (SQL engine or HTML parser).  Their purpose is to *neutralise* characters that would otherwise be interpreted as control syntax.

| Function | Primary target | Typical use‑case in the lab | How it works (step‑by‑step) | Why it prevents the specific attack |
|----------|----------------|----------------------------|-----------------------------|--------------------------------------|
| **`mysqli::real_escape_string()`** (or the procedural `mysqli_real_escape_string()`) | **MySQL** query strings | Sanitising values that are interpolated into an **SQL statement** (e.g. `INSERT`, `SELECT`) before the statement is sent to the DBMS. | 1. Receives the *raw* user input and the current MySQL connection handle.<br>2. Scans the string for characters that have a special meaning in MySQL syntax (most importantly the single‑quote `'`, double‑quote `"`, backslash `\`, NUL byte, newline `\n`, carriage‑return `\r`, and Control‑Z `\x1A`).<br>3. Prefixes each of those characters with a backslash (`\`). <br>4. Returns the *escaped* string, which can be safely concatenated into a query literal. | In an **SQL injection** the attacker tries to close the surrounding string literal (usually with `'`) and inject additional SQL tokens (`OR 1=1`, `UNION SELECT …`). By escaping every `'` as `\'` (and likewise for other meta‑characters), the DBMS treats those characters as *data* rather than as delimiters, so the injected payload becomes part of the literal value and cannot alter the statement’s grammar. |
| **`htmlentities()`** (PHP) | **HTML / browser rendering** | Sanitising data that will be placed inside an HTML document (e.g. inside `<p>`, `<div>`, attribute values) to avoid **Cross‑Site Scripting (XSS)**. | 1. Takes a string and an optional flag set (most commonly `ENT_QUOTES | ENT_SUBSTITUTE`), plus the character set (e.g. `UTF‑8`).<br>2. Scans the string for characters that have a special meaning in HTML markup: `<`, `>`, `&`, `"`, and `'` (if `ENT_QUOTES` is set).<br>3. Replaces each of those characters with the corresponding **named** or **numeric** HTML entity: `&lt;`, `&gt;`, `&amp;`, `&quot;`, `&#039;`.<br>4. Returns the transformed string, which can be echoed directly into the page. | In an **XSS** attack an attacker injects a snippet such as `<script>alert('x')</script>` that the browser would execute. When `htmlentities()` converts the `<` and `>` to `&lt;` and `&gt;`, the browser displays the string literally (`<script>…</script>`) instead of interpreting it as markup. Thus the malicious script never runs, and the page’s DOM remains untouched. |

### Detailed reasoning for each function  

#### 1. `mysqli::real_escape_string()`  

* **Context** – The function is defined by the *MySQLi* extension; it operates **client‑side** before the query is transmitted to the server.  
* **Algorithmic guarantee** – MySQL’s manual specifies that after escaping, the resulting string is *safe* to enclose in single quotes (`'…'`) in an SQL statement. This is because the backslash escape tells the parser to treat the following character literally.  
* **Limitations** – It does **not** escape identifiers (table/column names) and does not protect against logic errors (e.g., using unsanitised numeric input in a `WHERE` clause). Therefore, the recommended practice is to use **prepared statements**; however, in the lab the function demonstrates the classic *escaping* technique.  

#### 2. `htmlentities()`  

* **Context** – Part of PHP’s core string functions; works on **Unicode** strings when the proper charset is supplied.  
* **Algorithmic guarantee** – The HTML specification defines that any text rendered as the value of an entity is never parsed as markup. By converting every *dangerous* character to its entity reference, the function guarantees that the output cannot be interpreted as HTML tags, attribute delimiters, or script delimiters.  
* **Choice of flags** – Using `ENT_QUOTES` ensures that both double‑ and single‑quotes are encoded, which protects against injection into *both* attribute contexts (`<a href='…'>`) and JavaScript‑in‑HTML contexts (`onclick="…"`).  

### How the two functions complement each other  

| Attack vector | Vulnerable layer | Mitigation function | Resulting security property |
|---------------|------------------|--------------------|------------------------------|
| **SQL Injection** | Database query parser | `mysqli::real_escape_string()` (or preferably prepared statements) | User input cannot alter query syntax; it is stored as literal data. |
| **Cross‑Site Scripting** | Browser HTML parser | `htmlentities()` | User input is rendered as text, never as executable markup or script. |

Both functions embody the **principle of “escaping at the point of context”**: *escape for SQL when the data is used in an SQL context; escape for HTML when the data is used in an HTML context*.  By applying the correct escaping routine, the lab demonstrates how each layer of a web application stack can be defended against its specific injection threat.
