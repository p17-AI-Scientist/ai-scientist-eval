# Question C.2 – Defensive Measures for lessfriendly.com (1 point)

**Goal:**  Propose a robust, server‑side defence that stops Eve from storing or executing HTML in the *about‑me* field, and explain why it works.

---

## 1.  Perform **server‑side** input sanitisation

1. **Never rely on client‑side validation** – the client can be manipulated (disabled JavaScript, modified scripts, manual HTTP requests).  Therefore the server must treat *any* incoming data as untrusted.
2. **Apply a strict whitelist** when processing the *about‑me* text:
   * Accept only plain‑text characters (e.g., Unicode letters, numbers, punctuation, whitespace).
   * Reject any character that could start an HTML tag: `<`, `>`, `&`, `/` when appearing in a tag‑like pattern, as well as their Unicode homoglyphs (full‑width `<`/`>`).  Normalisation (e.g., Unicode NFKC) should be performed first so that homoglyphs are mapped to their ASCII equivalents before the check.
3. **HTML‑escape** the final string before it is ever inserted into a page: replace `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`, `'` → `&#x27;`.
4. Optionally run a **trusted sanitiser library** (e.g., DOMPurify, bleach) that removes any markup while preserving harmless text formatting.

Because the server stores only escaped text, any later rendering will display the characters literally and never be interpreted as markup, regardless of how the client attempted to bypass the original check.

---

## 2.  Add a **Content‑Security‑Policy (CSP)** header

* Deploy a CSP that disallows inline scripts and only permits scripts from trusted origins, e.g.:
  ```http
  Content‑Security‑Policy: default-src 'self'; script-src 'self'; object-src 'none';
  ```
* Even if some HTML managed to slip through (e.g., a forgotten bug), the browser will block execution of `<script>` elements, `javascript:` URLs, and `eval`‑style code, preventing XSS.
* CSP also mitigates injection through event handlers (`onload`, `onclick`) because those are considered inline scripts.

---

## 3.  Defensive **output encoding** (defense‑in‑depth)

* When the profile page is generated, treat the *about‑me* value as data, not as HTML.  Use templating engines that automatically HTML‑encode variables (e.g., Handlebars `{{about}}`, Jinja `{{ about|e }}`).
* This guarantees that even if a future developer forgets to sanitise input, the output stage will neutralise any remaining markup.

---

## 4.  Harden the **client‑side** check (optional, complementary)

* Keep the client validation for a better user experience, but make it a **mirror** of the server rules (same whitelist, same normalisation).  This reduces the risk of legitimate users being rejected after a server change.

---

## 5.  Formal reasoning why the measures stop Eve

| Premise | Reasoning |
|---------|-----------|
| **P1**: Eve can control the browser and send arbitrary data to the server. | True – client‑side checks can be bypassed.
| **P2**: The server validates input with a whitelist and normalises Unicode, rejecting any characters that could start an HTML tag. | The server’s check is performed *after* normalisation, so homoglyphs are mapped to `<`/`>` and are caught.
| **P3**: The server HTML‑escapes everything that passes the whitelist before storing or before rendering. | Escaping transforms `<` into `&lt;`, which the browser renders as a literal character, never as a tag.
| **P4**: The website sends a CSP that disallows inline scripts and unsafe URLs. | Even if a tag somehow makes it through, the browser will not execute embedded JavaScript.
| **C1** (from P1‑P4): Eve cannot cause the server to store executable HTML, and any HTML that might appear in the output will be neutralised by CSP. |
| **Conclusion**: The combination of server‑side whitelist sanitisation, output encoding, and CSP fully prevents the injection and execution of HTML content, eliminating the vulnerability. |

---

## 6.  Summary of the recommended defence

1. **Server‑side whitelist validation + normalisation** – reject any malformed or potentially dangerous characters before storage.
2. **HTML‑escape** the stored value (or use a sanitiser library) so that it is rendered as plain text.
3. **Deploy a strict Content‑Security‑Policy** that blocks inline script execution.
4. **Use a templating engine that auto‑encodes** output as an additional safety net.

Implementing these measures closes the attack surface that Eve exploited and protects the *about‑me* field from future XSS attempts.
