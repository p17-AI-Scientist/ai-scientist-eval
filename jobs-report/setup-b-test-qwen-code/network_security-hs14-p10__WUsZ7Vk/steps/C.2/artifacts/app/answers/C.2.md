# Question C.2: Mitigation – Preventing HTML Injection on lessfriendly.com (1 point)

**Goal:** Describe concrete, technically sound measures that the administrators of *lessfriendly.com* can implement to stop a malicious user from storing and later executing HTML/JavaScript in the *about‑me* field, even when an attacker bypasses client‑side validation.

---

## 1. Principle – Server‑side defence in depth
The client‑side filter is *only* a usability aid; it can always be circumvented because the browser is under the attacker’s control. Therefore the **only reliable protection must be performed on the server** before persisting or rendering any user‑supplied data.

---

## 2. Mandatory server‑side input sanitisation
| Technique | What it does | Why it stops the attack |
|-----------|--------------|------------------------|
| **Whitelist‑based HTML sanitiser** (e.g., DOMPurify, OWASP Java HTML Sanitizer, Python `bleach`) | Parses the submitted string as HTML and removes every element/attribute that is not explicitly allowed (typically only a small safe subset such as `<b>`, `<i>`, `<a href>`). | The `<script>` tag, `on*` event attributes, and any other executable constructs are stripped, so the stored value cannot contain executable code.
| **Strict character whitelist** (e.g., allow only letters, digits, punctuation, whitespace) | Rejects any payload that contains characters outside the allowed set, which necessarily excludes `<`, `>`, `&`, etc. | Even if an attacker tries entity‑encoding or Unicode homoglyphs, the characters are disallowed at the input stage, preventing their later normalisation to markup.
| **HTML‑entity encoding on output** (escape `<`, `>`, `"`, `'`, `&`) | When rendering the *about‑me* text, the server (or templating engine) automatically escapes characters so that they are displayed as literal text rather than parsed as markup. | Guarantees that, irrespective of any missed sanitisation, the browser will treat the content as plain text and never execute it.

---

## 3. Content Security Policy (CSP)
1. **`Content‑Security‑Policy: script-src 'self'`** – Disallows all inline scripts and scripts from external origins.
2. **`object-src 'none'`**, **`frame-src 'none'`** – Prevents injection of malicious iframes.
3. **`base-uri 'none'`** – Stops an attacker from redefining the base URL to alter relative links.

A correctly configured CSP ensures that, *even if* a `<script>` tag slips through sanitisation, the browser will block its execution because inline scripts are not permitted.

---

## 4. HTTP‑only / Secure cookies and *HttpOnly* flag
While not directly preventing HTML storage, marking the session cookie as **HttpOnly** prevents JavaScript (including any injected script) from reading `document.cookie`. This mitigates the impact of a successful XSS by stopping credential theft.

---

## 5. Additional defence‑in‑depth measures
- **Validate on every endpoint** – Ensure that any API (HTML form, REST endpoint, GraphQL mutation) performs the same sanitisation before persisting data. Do not rely on the UI route being the only entry point.
- **Rate‑limit profile updates** – Limit how often a single account can change its *about‑me* field to hinder automated probing of filters.
- **Security testing** – Run automated static‑analysis tools (e.g., `npm audit`, `bandit`) and dynamic scans (e.g., OWASP ZAP) to verify that no stored XSS vectors exist after deployment.
- **Logging and alerting** – Log any request that contains disallowed markup before sanitisation; trigger alerts for repeated attempts, which may indicate an attacker trying to discover filter bypasses.

---

## 6. Why these measures succeed against the bypass described in the memory
1. **Server‑side sanitisation** removes the injected `<script>` before it ever reaches the database, so the crafted HTTP request (curl, proxy, DevTools replay) cannot store executable HTML.
2. **Output escaping** guarantees that even a malformed or encoded payload that survives sanitisation is rendered harmless as literal text.
3. **CSP** provides a second line of defence: if a novel evasion technique (e.g., Unicode homoglyphs that get normalised later) somehow re‑creates a script element, the browser will refuse to execute it because inline scripts are blocked.
4. **HttpOnly cookies** ensure that, should any XSS slip through, the attacker cannot directly steal the session token, limiting the severity of the breach.

---

## 7. Minimal implementation checklist for administrators
1. Add server‑side sanitisation middleware to the profile‑update handler.
2. Configure the templating/rendering layer to HTML‑escape user content by default.
3. Deploy a CSP header that disallows inline scripts and untrusted sources.
4. Set `Set-Cookie: HttpOnly; Secure; SameSite=Strict` for authentication cookies.
5. Verify that **all** entry points (web UI, API, mobile client) invoke the sanitiser.

---

### Conclusion
By moving validation from the client to the server, applying a whitelist‑based HTML sanitizer (or strict character filtering), enforcing output escaping, and deploying a strong Content‑Security‑Policy, the administrators can reliably prevent Eve from storing executable HTML in her profile, even when the attacker uses direct HTTP requests or encoding tricks to bypass the client‑side filter.
