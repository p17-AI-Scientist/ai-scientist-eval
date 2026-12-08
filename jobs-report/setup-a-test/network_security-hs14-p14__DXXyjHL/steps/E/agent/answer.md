# E. `real_escape_string()` and `htmlentities()`

**`real_escape_string()`**  
This is a database-library function (for example `mysqli_real_escape_string()` in PHP) that escapes special characters in a string so the string can be safely placed inside an SQL string literal. It takes the database connection’s character set into account and prefixes characters that have special meaning to the SQL parser—typically the single quote `'`, double quote `"`, backslash `\`, and NUL—with an escape character (usually a backslash). For example, a quote inside user input is turned into an escaped quote, so it cannot terminate the surrounding SQL string and inject additional SQL syntax.

*Reasoning:* SQL injection commonly works by breaking out of a quoted string in a query and appending attacker-controlled SQL. Escaping the quote characters removes that breakout, so the input is treated as data rather than SQL code. This is why `real_escape_string()` is used to prevent SQL injection when building SQL queries with string literals.

**`htmlentities()`**  
This is a PHP function that converts characters into their corresponding HTML entities. In particular, characters that have special meaning in HTML—such as `<`, `>`, `&`, and quotes—are replaced by entity encodings (for example `<` becomes `&lt;` and `>` becomes `&gt;`). The resulting string is still displayed as the original text by a browser, but the browser does not interpret those characters as HTML markup.

*Reasoning:* XSS often occurs when user-controlled input is inserted into an HTML page without encoding, letting an attacker inject tags such as `<script>`. By converting `<` and `>` into entities, `htmlentities()` ensures the browser treats the input as text rather than as executable markup or script. Hence it is used to prevent XSS in HTML output contexts.

**Important limitation.**  
`real_escape_string()` protects only when the input is used inside a properly quoted SQL string literal; it is not a substitute for parameterized/prepared statements. Likewise, `htmlentities()` protects HTML body/text contexts; different contexts (HTML attributes, JavaScript, URLs, CSS) require their own appropriate encoding.
