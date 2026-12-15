# Question C.2: Preventing HTML Injection — Server-Side Defenses

## Problem Statement

lessfriendly.com uses a **client-side** JavaScript script to detect and block HTML content in users' *about me* profile fields. As established in Question C.1, this restriction is trivially bypassed: an attacker can disable JavaScript, use an intercepting proxy, craft direct HTTP requests, or manipulate the DOM via browser developer tools. The question asks how the administrators of lessfriendly.com can **actually prevent** HTML content from being embedded in profiles.

---

## Core Principle

**Server-side validation is the only enforceable security boundary.** Because the attacker controls their own client environment, no client-side check is trustworthy. Administrators must implement their own input validation and sanitization on the server, which is under the administrators' sole control.

---

## Defense 1: Server-Side Input Validation (Primary Defense)

### Mechanism

The server must independently validate **every** incoming request — regardless of whether the client reported that validation passed. Upon receiving the *about me* content in an HTTP `POST` (or `PUT`) request, the server scans the input for HTML markup patterns (e.g., angle-bracket-delimited tags like `<script>`, `<a>`, `<img>`, or HTML entities) and rejects the request if any are found.

### Concrete implementation

```python
import re

HTML_TAG_PATTERN = re.compile(r'<[^>]+>')

def validate_about_me(text: str) -> bool:
    """Return True if the text contains no HTML, False otherwise."""
    if HTML_TAG_PATTERN.search(text):
        return False
    return True
```

If validation fails, the server responds with a `400 Bad Request` (or `403 Forbidden`) error and does **not** store the content.

### Why it works

The server has authoritative control over its request processing pipeline. An attacker cannot modify the server's code or logic, so any validation enforced there is reliable — assuming the implementation is correct and the server itself is not compromised.

---

## Defense 2: Input Sanitization (Stripping HTML)

### Mechanism

Rather than rejecting HTML outright, the server can strip all HTML tags and attributes from the input before storing it. This preserves the user's text content while removing any markup. This approach is appropriate if the site wants to allow simple formatting (e.g., bold, links) while still blocking dangerous constructs, or if it wants a softer error experience (e.g., "HTML has been removed from your text" rather than "Request rejected").

### Concrete implementation

```python
import re

def sanitize_html(text: str) -> str:
    """Remove all HTML tags from text."""
    return re.sub(r'<[^>]*>', '', text)
```

For more nuanced control (allowing only safe tags while stripping dangerous ones), a well-vetted library such as **OWASP Java HTML Sanitizer**, **Python Bleach**, or similar should be used. Hand-rolled allow-lists are error-prone.

### Why it works

Even if an attacker bypasses all client-side checks and sends HTML in a request, the server cleans the input before persistence. The stored profile data contains only plain text.

---

## Defense 3: Output Encoding (Defense-in-Depth Against XSS)

### Mechanism

If, for any reason, HTML content somehow reaches the database (e.g., legacy data, a bug in sanitization logic, or a deliberate decision to allow safe HTML), the server must **encode output** when rendering user-generated content in HTML responses. This ensures that any stored HTML is rendered as plain text rather than executed as markup.

### Concrete techniques

- **Escape HTML entities on output**: Convert `<` to `&lt;`, `>` to `&gt;`, `&` to `&amp;`, `"` to `&quot;`, and `'` to `&#x27;`.
- **Use templating engines with auto-escaping** (e.g., Jinja2 with autoescape enabled, React's JSX encoding, Django's auto-escaping).
- **Set `Content-Type` header correctly** so the browser treats the response as the declared type.

### Why it works

Output encoding ensures that even if malicious HTML slips past input validation, it cannot be interpreted as executable markup by the browser. This is a critical layer in a defense-in-depth strategy.

---

## Defense 4: Content Security Policy (CSP) Headers

### Mechanism

The server should send a `Content-Security-Policy` HTTP response header that restricts which resources the browser is allowed to load and which scripts can execute. This mitigates the impact of any XSS that does manage to inject HTML/JavaScript.

### Example header

```
Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline';
```

### Why it works

Even if an attacker injects a `<script>` tag into a profile, CSP prevents it from executing because inline scripts are blocked by the `script-src 'self'` directive. CSP is a **defense-in-depth** measure, not a replacement for input validation.

---

## Defense 5: Allow-Listed HTML (If Formatting Is Desired)

### Mechanism

If the site administrators wish to allow *some* HTML formatting (e.g., bold, italics, links) while blocking dangerous content, they should implement a strict **allow-list** of permitted tags and attributes. Any HTML not on the allow-list is stripped or rejected.

### Example allowed tags and attributes

- Tags: `<b>`, `<i>`, `<u>`, `<a>`, `<br>`, `<p>`
- Attributes for `<a>`: `href` (with a URL scheme allow-list restricting to `http:` and `https:`)

### Recommended approach

Use a well-maintained, purpose-built library rather than a custom regex:

```python
import bleach

ALLOWED_TAGS = ['b', 'i', 'u', 'a', 'br', 'p']
ALLOWED_ATTRS = {
    'a': ['href', 'title'],
}

def sanitize_allow_listed_html(text: str) -> str:
    return bleach.clean(text, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS, strip=True)
```

### Why it works

A strict allow-list ensures that only known-safe HTML constructs are permitted. Dangerous tags like `<script>`, `<img onerror=...>`, `<iframe>`, and `<svg onload=...>` are automatically excluded because they are not on the list.

---

## Recommended Architecture: Layered Defense

The most robust approach combines multiple layers:

```
Client (UX friction)  →  Server Validation  →  Sanitization  →  Database  →  Output Encoding  →  Browser
   (blocks          →   (rejects invalid     →  (cleans       →  (stores    →  (escapes on     →  (renders
   accidental       →    input)              →   dangerous     →   clean     →   output)         →   safe
   mistakes)                              →   content)      →   data)                       →   content)
```

### Summary of layers

| Layer | Purpose | Reversible by attacker? |
|-------|---------|------------------------|
| Client-side check | UX convenience, blocks accidental mistakes | **Yes** (trivially) |
| Server-side validation | Rejects input containing HTML | **No** |
| Server-side sanitization | Strips HTML before storage | **No** |
| Output encoding | Prevents stored content from executing | **No** |
| Content Security Policy | Mitigates impact of any XSS | **No** (enforced by browser) |

---

## Conclusion

To prevent Eve from embedding HTML content in her *about me* profile, the administrators of lessfriendly.com must implement **server-side input validation and/or sanitization**. The client-side check should be treated solely as a user-experience enhancement — useful for providing instant feedback to legitimate users — but never as the sole enforcement mechanism. A defense-in-depth strategy that combines server-side validation, output encoding, and CSP headers provides the strongest protection against HTML injection and its potential consequences (such as cross-site scripting attacks).
