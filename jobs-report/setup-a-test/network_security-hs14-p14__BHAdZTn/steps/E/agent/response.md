

### Function: `real_escape_string()`

**Mechanism and Description:**
The function `real_escape_string()` (commonly implemented as `mysqli_real_escape_string()` or `mysql_real_escape_string()` in PHP) is a data sanitization tool designed for interacting with database management systems. Its primary mechanism is to scan an input string for characters that have special meaning in SQL syntax—such as single quotes (`'`), double quotes (`"`), backslashes (`\`), NUL bytes, and control characters—and escape them. This is typically achieved by prefixing these characters with a backslash (or using specific binary escaping) so that the database engine interprets them as literal data points rather than structural command characters.

**Prevention of SQL Injection:**
SQL injection occurs when an attacker manipulates input fields to alter the logic of a backend SQL query, often by breaking out of a string context using quotes. By applying `real_escape_string()`, the application ensures that any delimiter characters present in user input are escaped. For example, if a user attempts to inject code like `' OR '1'='1`, the function transforms the quote into `\'`. The resulting SQL query treats the input as a literal string value, thereby preventing the attacker from closing the string and appending malicious SQL commands.

---

### Function: `htmlentities()`

**Mechanism and Description:**
The function `htmlentities()` is a data encoding tool used to prepare text for safe display within an HTML document. Its mechanism involves converting characters that are reserved for HTML syntax into their corresponding entity codes. For instance, it replaces less-than signs (`<`) with `&lt;`, greater-than signs (`>`) with `&gt;`, ampersands (`&`) with `&amp;`, and quotes (`"`, `'`) with `&quot;` or `&#39;`. This process ensures that the browser's HTML parser treats the content as text data rather than interpreting it as structural markup.

**Prevention of XSS (Cross-Site Scripting):**
Cross-Site Scripting (XSS) attacks rely on injecting malicious client-side scripts (typically JavaScript) into web pages viewed by other users. When the browser parses the page, it executes any valid script tags it finds. By encoding the output using `htmlentities()`, the function converts the angle brackets `<` and `>` of potential script tags (e.g., `<script>`) into their entity equivalents (`&lt;script&gt;`). Consequently, the browser renders this sequence as plain text on the screen instead of interpreting it as an executable script tag, effectively neutralizing the XSS payload.