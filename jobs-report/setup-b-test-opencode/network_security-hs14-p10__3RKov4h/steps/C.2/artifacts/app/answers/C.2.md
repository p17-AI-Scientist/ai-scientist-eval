# Question C.2: Preventing HTML Injection on lessfriendly.com

## The Fundamental Principle

Client-side checks are **usability aids only**. The **only** effective defense is **server-side enforcement** — the server must validate every request it receives, regardless of how that request was constructed.

---

## Solution: Server-Side HTML Sanitization

When the server receives the `POST /profile/update` request, it must **sanitize** the `about_me` field before storing it. Sanitization means stripping or escaping every HTML tag, attribute, and event handler.

### Implementation

```python
import bleach

def update_profile(user_id, about_me):
    # Strip all HTML tags, leaving only plain text
    safe_text = bleach.clean(about_me, tags=[], attributes={}, strip=True)
    store_in_database(user_id, safe_text)
```

`bleach.clean()` with `tags=[]` and `strip=True` removes `<script>`, `<img>`, `<iframe>`, `<svg>`, `<a>`, and every other HTML element, converting them to plain text.

### Why this works

The sanitization occurs on the server, in a trusted execution environment that the attacker cannot modify or bypass. Whether the request comes from the real browser, a proxy, `curl`, or any other client, the server applies the same sanitization logic.

---

## Defense in Depth

### 1. HTTP Content-Type Header

The response serving the profile page must declare a correct content type:

```
Content-Type: text/html; charset=utf-8
```

This ensures the browser parses the response as HTML and renders the sanitized text correctly.

### 2. Context-Aware Output Encoding

When rendering the `about_me` field in an HTML page, the server must apply **HTML entity encoding** to any special characters:

| Character | Encoded |
|---|---|
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |
| `"` | `&quot;` |
| `'` | `&#x27;` |

This guarantees that even if the stored content somehow contains raw `<` or `>` characters, the browser renders them as literal text rather than interpreting them as HTML tags.

Most modern frameworks (Django, Rails, Spring, etc.) handle this **automatically** in their templating engines when using auto-escaping features.

### 3. Content Security Policy (CSP) Header

The server should set a strict CSP header to prevent inline scripts from executing even if they are somehow injected:

```
Content-Security-Policy: default-src 'self'; script-src 'self'
```

This policy disallows inline `<script>` blocks (no `'unsafe-inline'`) and prevents loading scripts from external domains. An injected `<script src="https://evil.example.com/miner.js">` would be blocked by this header.

### 4. Allow-Listed HTML (If Rich Formatting Is Desired)

If lessfriendly.com wants to allow *some* formatting (bold, italic, links) without enabling script execution, it should use an **allow-list** approach — only the explicitly permitted tags and attributes are kept:

```python
safe_text = bleach.clean(about_me, tags=['b', 'i', 'em', 'strong', 'a'],
                         attributes={'a': ['href', 'rel', 'target']},
                         strip=True)
```

Even `href` attributes must be validated to reject `javascript:` and `data:` URL schemes.

---

## Summary

The administrators must **never rely on client-side validation alone**. The correct architecture is:

1. **Server-side sanitization** on every write to the database — the authoritative enforcement point.
2. **Output encoding** on every read when rendering — defense in depth.
3. **CSP headers** — final safety net that blocks inline script execution even if sanitization fails.

These three layers together ensure that even if a client-side bypass (as described in C.1) or a sanitization bug occurs, the impact is contained.
