### Functions to Prevent SQL Injection and XSS Attacks

In the lab, the functions `real_escape_string()` and `htmlentities()` are used to prevent SQL injection and Cross-Site Scripting (XSS) attacks, respectively. Each function plays a crucial role in securing web applications by sanitizing user input.

#### real_escape_string()

**Purpose**:

The `real_escape_string()` function is used to escape special characters in a string for use in an SQL statement, preventing SQL injection attacks.

**Mechanism**:

1. **Character Escaping**:
   - The function escapes special characters such as `\`, `
`, ``, `\x00`, `\x1a`, `'`, `"`, and `	` by adding a backslash before them. This ensures that these characters are treated as literal characters rather than part of an SQL command.
   ```php
   $escaped_string = real_escape_string($conn, $user_input);
   ```

2. **Preventing SQL Injection**:
   - By escaping special characters, `real_escape_string()` prevents malicious SQL code from being executed. For example, if a user inputs `'; DROP TABLE users; --`, the function will escape the single quotes and other special characters, rendering the input harmless.
   ```php
   $user_input = "'; DROP TABLE users; --";
   $escaped_input = real_escape_string($conn, $user_input);
   // Result: \'; DROP TABLE users; --
   ```

3. **Database Connection**:
   - The function requires a database connection handle as its first argument, ensuring that the escaping is done in the context of the specific database being used.

#### htmlentities()

**Purpose**:

The `htmlentities()` function is used to convert special characters to HTML entities, preventing Cross-Site Scripting (XSS) attacks.

**Mechanism**:

1. **Character Conversion**:
   - The function converts special characters to their corresponding HTML entities. For example, `<` is converted to `&lt;`, `>` is converted to `&gt;`, and `&` is converted to `&amp;`. This ensures that these characters are displayed as text rather than being interpreted as HTML or JavaScript code.
   ```php
   $sanitized_string = htmlentities($user_input, ENT_QUOTES, 'UTF-8');
   ```

2. **Preventing XSS Attacks**:
   - By converting special characters to HTML entities, `htmlentities()` prevents malicious scripts from being executed. For example, if a user inputs `<script>alert('XSS');</script>`, the function will convert the angle brackets and other special characters to their corresponding HTML entities, rendering the script harmless.
   ```php
   $user_input = "<script>alert('XSS');</script>";
   $sanitized_input = htmlentities($user_input, ENT_QUOTES, 'UTF-8');
   // Result: &lt;script&gt;alert(&#039;XSS&#039;);&lt;/script&gt;
   ```

3. **Encoding**:
   - The function supports different encodings, such as UTF-8, ensuring that the conversion is done correctly for the specified character encoding.

### Summary

- `real_escape_string()` is used to escape special characters in a string for use in an SQL statement, preventing SQL injection attacks.
- `htmlentities()` is used to convert special characters to HTML entities, preventing Cross-Site Scripting (XSS) attacks.

Both functions are essential for securing web applications by sanitizing user input and preventing common types of attacks.