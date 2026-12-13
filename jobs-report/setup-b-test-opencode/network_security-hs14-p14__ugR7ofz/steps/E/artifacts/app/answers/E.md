In the context of application security, the functions `real_escape_string()` and `htmlentities()` are used to prevent SQL injection and Cross-Site Scripting (XSS) attacks, respectively. Here's an explanation of what each function does:

### real_escape_string()

**Purpose**: Prevents SQL injection attacks.

**Functionality**:
- `real_escape_string()` is a function commonly used in database interactions, particularly with MySQL.
- It escapes special characters in a string to be used in an SQL statement, making it safe to include in a query.
- Special characters that are escaped include `NUL`, `\n`, `\r`, `\\`, `'`, `"`, `\x00`, and others that have special meanings in SQL.
- By escaping these characters, the function ensures that they are treated as literal characters rather than part of an SQL command.

**Example**:
```php
$username = $mysqli->real_escape_string($_POST['username']);
$query = "SELECT * FROM users WHERE username = '$username'";
```
In this example, any special characters in the `$_POST['username']` input are escaped, preventing an attacker from injecting malicious SQL code.

### htmlentities()

**Purpose**: Prevents Cross-Site Scripting (XSS) attacks.

**Functionality**:
- `htmlentities()` converts special characters to HTML entities, which are then displayed as text rather than being interpreted as HTML or JavaScript code.
- This function is particularly useful when displaying user input in a web page, as it ensures that any HTML or JavaScript code included in the input is rendered as text rather than being executed.
- For example, characters like `<`, `>`, `&`, `"`, and `'` are converted to their corresponding HTML entities `&lt;`, `&gt;`, `&amp;`, `&quot;`, and `&#039;`, respectively.

**Example**:
```php
$user_input = htmlentities($_POST['user_input']);
echo "<div>$user_input</div>";
```
In this example, any HTML or JavaScript code included in `$_POST['user_input']` is converted to HTML entities, preventing it from being executed as code and thus mitigating the risk of XSS attacks.

### Summary

- **real_escape_string()**: Escapes special characters in a string to be used in an SQL statement, preventing SQL injection attacks.
- **htmlentities()**: Converts special characters to HTML entities, preventing Cross-Site Scripting (XSS) attacks by ensuring that user input is displayed as text rather than being executed as code.

Both functions are crucial for securing web applications against common injection attacks.