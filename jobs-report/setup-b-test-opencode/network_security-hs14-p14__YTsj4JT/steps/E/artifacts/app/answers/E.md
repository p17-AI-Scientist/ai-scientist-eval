# Question E: Application Security

## Overview

In the lab, two PHP functions were used as defensive measures against common web application attacks:

- **`real_escape_string()`** — used to prevent **SQL injection** attacks.
- **`htmlentities()`** — used to prevent **Cross-Site Scripting (XSS)** attacks.

Both functions operate on the principle of **input sanitization**: transforming untrusted user input so that it is treated as **data** rather than **executable code** by the target interpreter (the SQL database or the web browser).

---

## 1. `real_escape_string()` — Preventing SQL Injection

### What It Does

`real_escape_string()` (an alias of `mysqli_real_escape_string()`) escapes special characters in a string so that it is safe to embed within an **SQL query**. It prepends a backslash (`\`) to characters that have special meaning in the SQL syntax, effectively neutralizing their structural role.

The characters typically escaped include:

| Character | ASCII Code | Why It Is Dangerous in SQL                        |
|-----------|------------|---------------------------------------------------|
| `\0`      | 0          | Null byte — can truncate strings.                 |
| `\n`      | 10         | Newline — can interfere with multi-line queries.  |
| `\r`      | 13         | Carriage return — similar to newline.             |
| `\`       | 92         | Backslash — the escape character itself.          |
| `'` (or `"`) | 39/34  | Quote — can break out of a string literal.        |
| `%`       | 37         | Wildcard — used in `LIKE` clauses.                |
| `�` (CTRL-Z) | 26    | End-of-file indicator on some systems.            |

Most importantly, the **single quote** (`'`) is escaped because it delimits string literals in SQL. An unescaped quote allows an attacker to **terminate the intended string and inject arbitrary SQL**.

### Example

**Vulnerable code:**

```php
$username = $_POST['username'];
$query = "SELECT * FROM users WHERE username = '$username'";
```

An attacker could submit the username `' OR '1'='1` — resulting in:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1';
```

This always evaluates to true, bypassing authentication.

**Sanitized code:**

```php
$username = real_escape_string($_POST['username']);
$query = "SELECT * FROM users WHERE username = '$username'";
```

Now the attacker's input `' OR '1'='1` becomes `'\' OR \'1\'=\'1` — the quotes are escaped with backslashes, so the database interprets the entire input as a **literal string** rather than SQL syntax. The query searches for a username that literally contains those characters, and no injection occurs.

### Why It Works (and Its Limitations)

- **How it works:** By escaping the quote characters, the attacker's input cannot terminate the string literal, and any subsequent SQL code is treated as data.
- **Limitation:** `real_escape_string()` only works correctly if the **character set** of the MySQL/MariaDB connection is properly configured (via `SET NAMES` or equivalent). In multi-byte character encodings (e.g., `big5` or `gbk`), certain byte sequences can be interpreted as valid multi-byte characters that contain a byte equivalent to a backslash, allowing an **overlong sequence attack** to bypass escaping. For robust protection, **parameterized queries (prepared statements)** are the recommended approach, as they separate SQL structure from data entirely, eliminating the possibility of injection regardless of character set.

---

## 2. `htmlentities()` — Preventing Cross-Site Scripting (XSS)

### What It Does

`htmlentities()` converts **all applicable characters** in a string to their corresponding **HTML entity** equivalents. Characters that have special meaning in HTML — particularly those that could alter the document structure or be interpreted as code — are replaced by their entity representations.

The most relevant conversions for XSS prevention are:

| Original Character | HTML Entity | ASCII Code |
|--------------------|-------------|------------|
| `&`                | `&amp;`     | 38         |
| `<`                | `&lt;`      | 60         |
| `>`                | `&gt;`      | 62         |
| `"`                | `&quot;`    | 34         |
| `'`                | `&#039;`   | 39         |

Of these, **`<`**, **`>`**, and **`"`** are the most critical for XSS defense:

- **`<` → `&lt;`**: Prevents the browser from interpreting user input as the start of an HTML tag.
- **`>` → `&gt;`**: Completes the neutralization (a lone `>` without a matching `<` is harmless, but escaping it is good practice).
- **`"` → `&quot;`**: Prevents breaking out of HTML attribute values (e.g., `<input value="...">`).

### Example

**Vulnerable code:**

```php
$message = $_GET['comment'];
echo "User said: " . $message;
```

An attacker could submit `<script>alert('XSS')</script>` as the comment. The browser would execute the JavaScript, potentially stealing session cookies or performing actions on behalf of the user.

**Sanitized code:**

```php
$message = $_GET['comment'];
echo "User said: " . htmlentities($message);
```

Now the attacker's input `<script>alert('XSS')</script>` is converted to:

```
&lt;script&gt;alert(&#039;XSS&#039;)&lt;/script&gt;
```

The browser renders this as the **plain text** `<script>alert('XSS')</script>` on the page — the `<script>` tag is **not interpreted as code**, so no JavaScript executes.

### Why It Works (and Its Limitations)

- **How it works:** By converting the angle brackets (`<`, `>`) and quotes to their entity forms, the browser's HTML parser treats the content as inert text rather than markup or script.
- **Character set argument:** `htmlentities()` accepts a second argument specifying the character encoding (e.g., `htmlentities($str, ENT_QUOTES, 'UTF-8')`). Using an incorrect character set can lead to **character encoding-based XSS bypasses**, where certain byte sequences in multi-byte encodings produce `>` or `<` characters that were not converted. **Always specify UTF-8 explicitly.**
- **Context dependence:** `htmlentities()` is appropriate for output in **HTML body** context. For output inside **JavaScript strings**, **CSS**, or **URL** contexts, different encoding functions are needed (e.g., `json_encode()` for JavaScript). Misusing context leads to incomplete protection.
- **Not a silver bullet:** If the application later decodes entities (e.g., stores and re-renders with `html_entity_decode()`), the protection is nullified. **Output encoding must be applied at the last possible moment — right before rendering.**

---

## Comparison Summary

| Feature             | `real_escape_string()`                         | `htmlentities()`                                |
|----------------------|------------------------------------------------|--------------------------------------------------|
| **Attack mitigated** | SQL Injection                                  | Cross-Site Scripting (XSS)                       |
| **Target interpreter** | SQL database engine                          | Web browser's HTML parser                        |
| **Mechanism**        | Escapes SQL-special characters (primarily quotes) with backslashes | Converts HTML-special characters (`<`, `>`, `"`, `&`) to entity codes |
| **Best practice**    | Use **parameterized queries** instead (prepared statements) | Use **output encoding** at render time; always specify charset (UTF-8) |
| **Scope**            | Applied to input before embedding in SQL       | Applied to output before embedding in HTML       |

Both functions embody the defense-in-depth principle: while parameterized queries and Context-Aware Output Encoding are the gold standards, `real_escape_string()` and `htmlentities()` provide practical, immediate mitigation against injection and XSS attacks when used correctly.
