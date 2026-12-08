

The server's defense relies on a naive, static string-matching rule. This approach is fundamentally flawed because SQL syntax is highly flexible, and web applications typically process input through multiple encoding/decoding stages before query execution. The defense can be defeated using the following techniques:

1. **Case Variation**: If the filter is implemented as a simple case-sensitive string check, an attacker can simply use mixed case or lowercase to bypass it.
   *Example:* `' or '1' = '1`

2. **Whitespace and Comment Bypass**: SQL parsers are flexible regarding whitespace and ignore SQL comments. An attacker can replace the required spaces with tabs, newlines, or SQL comments (`/**/`). The application's string check will fail to match the exact substring, but the database parser will still execute the intended logic.
   *Example:* `'/**/OR/**/1=1--` or `'	OR	'1' = '1` (using a tab character instead of a space)

3. **Input Encoding Bypass**: Web frameworks typically URL-decode request parameters *after* raw request inspection or validation. If the server checks the raw HTTP payload before decoding, an attacker can submit the payload in URL-encoded form. The filter will see harmless encoded characters, but the web server will decode them before passing the string to the database.
   *Example:* `%27%20OR%20%271%27=%271%27` (which decodes to `' OR '1' = '1`)

4. **Alternative SQL Injection Syntax**: The filter specifically targets the exact substring `' OR '`. An attacker can bypass authentication using completely different SQL injection payloads that do not contain this string, such as `UNION`-based injection, boolean-based injection with different operators, or time-based blind injection.
   *Example:* `' UNION SELECT username, password FROM users--` or `' AND 1=1--`

**Conclusion:**
Static string filtering is brittle and easily circumvented by exploiting the flexibility of SQL syntax and the order of operations in web request processing. The only robust, protocol-level defense against SQL injection is to use **parameterized queries** (prepared statements), which force the database to treat user input strictly as data, completely neutralizing any attempt to inject executable SQL code regardless of formatting, encoding, or case.