# Answer to Question C.2: Preventing the Bypass

## Short Answer

The administrators must implement **server-side validation** of all input. Since client-side validation can always be bypassed (as demonstrated in Question C.1), the server must independently verify and reject any *about me* content that contains HTML tags.

---

## Required Defense: Server-Side Input Validation

The *fundamental* fix is to perform the same HTML-detection check **on the server** when it receives the POST request containing the *about me* content. The server should reject any request whose `about_me` field contains HTML tags (such as `<script>`, `<img>`, `<div>`, etc.), regardless of whether the client-side validation passed or not.

### Implementation Options

**Option 1: Reject HTML content entirely**

```python
# Server-side validation (conceptual Python)
import re

def sanitize_about_me(text):
    if re.search(r'<[^>]+>', text):  # Detects any HTML tags
        raise ValueError("HTML content is not allowed")
    return text
```

**Option 2: Strip/escape HTML characters (whitelisting approach)**

If the platform wants to support some limited formatting, use strict whitelisting of allowed characters rather than trying to blacklist dangerous tags:

```python
import html

def sanitize_about_me(text):
    return html.escape(text)  # Converts < to &lt;, > to &gt;, etc.
```

---

## Defense in Depth: Output Encoding

Even with server-side validation, a second layer of defense should be applied: **output encoding** (context-aware escaping) whenever the *about me* content is rendered on a page. If any HTML content somehow slips through, encoding ensures it is rendered as plain text rather than being interpreted as HTML/JavaScript.

```python
# When rendering the about me content on the profile page
from html import escape

profile_page += f"<div class='about-me'>{escape(user.about_me)}</div>"
```

---

## Why This Works

| Layer | Purpose | Bypassable? |
|-------|---------|-------------|
| Server-side input validation | Rejects HTML before storing | No — the server is under the administrators' control |
| Output encoding | Prevents stored content from being interpreted as HTML | No — encoding is applied on every render |

The server is the **only true trust boundary** in a web application. By moving the validation from the client (which the user controls) to the server (which the administrators control), the bypass is permanently prevented.

The combination of **server-side input validation** and **output encoding** implements a defense-in-depth strategy: input validation prevents bad data from being stored, while output encoding ensures that even if bad data somehow gets stored, it cannot be executed.
