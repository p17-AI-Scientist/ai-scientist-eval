---
name: Prevent HTML injection on lessfriendly.com
description: Server‑side and defense‑in‑depth measures to stop stored XSS in the about‑me field despite client‑side validation bypasses.
type: project
category: important_decision
keywords:
  - "HTML injection mitigation"
  - "server‑side sanitisation"
  - "Content Security Policy"
  - "lessfriendly.com XSS prevention"
  - "Eve HTML bypass"
  - "prevent stored XSS"
usage_scenarios:
  - "Implement sanitiser middleware for profile updates"
  - "Deploy CSP header that blocks inline scripts"
  - "Explain security controls to project stakeholders"
---
**Mitigation summary**
1. **Server‑side sanitisation** – Apply a whitelist‑based HTML sanitizer (e.g., DOMPurify, OWASP Java HTML Sanitizer, bleach) to strip all tags/attributes except a safe subset before persisting the `about‑me` text.
2. **Strict output escaping** – Ensure the rendering layer automatically escapes `<`, `>`, `&`, `"`, `'` so any residual markup is displayed as literal text.
3. **Content Security Policy** – Send a `Content‑Security‑Policy` header such as `script-src 'self'; object-src 'none'; base-uri 'none';` to block execution of any inline script that might slip through.
4. **HttpOnly & Secure cookies** – Mark authentication cookies as `HttpOnly` to prevent stolen scripts from reading session tokens.
5. **Validate every endpoint** – Enforce the same sanitisation on all APIs (web form, JSON API, GraphQL) so attackers cannot bypass via alternative routes.
6. **Rate‑limit profile edits** and **log/alert** attempts containing disallowed markup to detect probing.

**Why it works**: Server‑side sanitisation removes malicious tags before storage, output escaping guarantees safe rendering, and CSP provides a second‑line defence by refusing to execute any inline script that might be reconstructed later. Together these measures block the bypass techniques described in the "HTML bypass client‑side filter" memory (direct HTTP requests, developer‑tools replay, encoding tricks), ensuring that even crafted requests cannot store executable HTML.
