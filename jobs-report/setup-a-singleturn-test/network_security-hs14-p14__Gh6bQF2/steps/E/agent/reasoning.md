We need to answer Question E in Markdown. Explain real_escape_string() and htmlentities() functions used to prevent SQL injection and XSS. Provide rigorous reasoning.

We should write answer in /app/answers/E.md format: So just content of file: markdown with explanations.

We'll explain:

- real_escape_string(): function in MySQLi (and also in PHP's mysql_real_escape_string). It escapes special characters in a string used in SQL query by preceding them with backslashes, preventing them from being interpreted as SQL syntax. It handles characters like NUL, \n, \r, \, ', ", and Control-Z. This mitigates SQL injection by ensuring user input cannot break out of string literal.

- htmlentities(): converts characters to HTML entities. It transforms special characters like <, >, &, ", ' into their corresponding HTML entity equivalents (&lt;, &gt;, &amp;, &quot;, &#039;). This prevents XSS because when output is inserted into HTML, the browser renders them as literal characters rather than parsing as markup or script. It also optionally specify character set and flags.

We can also note that real_escape_string alone is not sufficient; prepared statements recommended.

Write with reasoning. Provide examples.

Let's craft answer.