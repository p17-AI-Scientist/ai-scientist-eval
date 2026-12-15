# Answer C.2: Defending Against HTML Injection When Client‑Side Checks Are Insufficient

**Goal:** Ensure that no HTML (including encoded or hidden variants) can ever be stored or rendered from a user’s *about‑me* field, thereby preventing XSS attacks such as those described in C.1.

---

## 1. Server‑Side Input Validation & Sanitisation (the primary defence)

1. **Reject any HTML before persistence**
   - Perform a strict validation step *after* the request reaches the server, **before** the data is written to the database.
   - Use a robust parsing library (e.g., OWASP Java HTML Sanitizer, DOMPurify for Node, html‑purifier for PHP) that **traverses the input as an HTML document** and removes *all* tags and attributes, regardless of encoding.
   - The validation must operate on the **decoded** representation (i.e., after entity‑decoding and normalising Unicode) so that `&lt;`, `&#60;`, `&#x3C;`, or full‑width `<` (`U+FF1C`) are all turned into the literal character `<` and then removed.

2. **Whitelist‑based sanitisation**
   - Instead of trying to blacklist a set of dangerous tags (`<script>`, `<iframe>`, …), define a **whitelist of safe markup** (e.g., only `<b>`, `<i>`, `<br>` if any formatting is allowed). Anything not on the list is stripped or escaped.
   - Convert the remaining safe tags to safe forms (e.g., `&lt;b&gt;` becomes `<b>` after sanitisation) and escape everything else (`<` → `&lt;`).

3. **Canonicalisation before checking**
   - Normalise the input to a single Unicode representation (NFC/NFKC) and decode HTML entities **twice** to defeat double‑encoding tricks.
   - Example procedure (pseudocode):
   ```
   raw = request.body.aboutMe
   decoded = html_entity_decode(raw)      // turn &lt; into <
   decoded = html_entity_decode(decoded) // handle double‑encoding
   normalized = unicode_normalize(decoded)
   if contains_any('<', '>', '&') then   // any leftover markup characters
       reject()
   ```
   - After this normalisation, a simple regex check for `<`/`>` is now sufficient because all hidden forms have been expanded.

---

## 2. Output‑Encoding (defence‑in‑depth)

Even with perfect input sanitisation, a second line of defence should be applied when the data is rendered:

- **HTML‑escape** the entire user‑generated string at the point of insertion into the page:
  ```html
  <div class="about-me">{{ escape(user.aboutMe) }}</div>
  ```
- This guarantees that any stray `<` that survived input checks will be displayed as the literal characters `&lt;` and `&gt;`, never interpreted as markup.
- Use the templating engine’s built‑in escaping facilities (e.g., `{{{ }}}` vs. `{{ }}` in Handlebars, `ejs.escapeXML`, etc.).

---

## 3. Content‑Security‑Policy (CSP) Header

A **Content‑Security‑Policy** that disallows inline scripts and only permits scripts from trusted origins mitigates the impact of any remaining XSS:

```http
Content‑Security‑Policy: default-src 'self'; script-src 'self' https://cdn.trusted.com; object-src 'none'; base-uri 'none';
```
- `script-src 'self'` blocks `<script>` elements that come from user‑generated content because they are not part of the original document.
- `unsafe‑inline` is omitted, so even if an attacker manages to inject a `<script>` tag, the browser refuses to execute it.
- The policy can also set `sandbox` on the container of the user profile to further restrict capabilities.

---

## 4. Strict CORS & Referrer Policies (optional hardening)

- Prevent the profile page from being loaded inside a malicious third‑party site using `X‑Frame‑Options: SAMEORIGIN` or `Content‑Security‑Policy: frame-ancestors 'self'`.
- These headers do not stop HTML injection directly but reduce the attack surface for secondary payloads.

---

## 5. Secure Development Practices

| Practice | Reasoning |
|----------|-----------|
| **Never rely on client‑side validation** | Client code can be disabled, modified, or bypassed by the attacker. The server must enforce the security policy. |
| **Run static analysis / fuzz testing on the sanitiser** | To ensure edge‑cases (entity decoding, Unicode homoglyphs, malformed HTML) are handled correctly. |
| **Log and monitor rejected payloads** | Allows administrators to detect attempted exploits and adjust the sanitisation rules if a new bypass is discovered. |

---

## 6. Summary of the Preventive Measures

1. **Server‑side sanitisation** using a mature library, with entity‑decoding, Unicode normalisation, and a whitelist of allowed tags.
2. **Escape user content on output** so that even accidental markup is shown as plain text.
3. **Deploy a strong CSP** that disables inline script execution.
4. **Reject or sanitise any request that still contains `<` or `>` after normalisation**.
5. **Log attempts** and keep the sanitisation library up‑to‑date.

By applying these measures, the administrators ensure that the *about‑me* field can never become a vector for XSS, regardless of how an attacker tries to circumvent client‑side checks.
