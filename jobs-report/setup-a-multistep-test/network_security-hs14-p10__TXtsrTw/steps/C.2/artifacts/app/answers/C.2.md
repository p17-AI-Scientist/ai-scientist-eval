**/app/answers/C.2.md**

---

## Defensive measures that stop all HTML‑injection attacks on *lessfriendly.com*

The root cause of the vulnerability is **relying on client‑side validation only**.  
An attacker can always bypass or tamper with JavaScript that runs in the browser, and any encoding/obfuscation that evades a naïve “look for `<`/`>`” test will be decoded by the browser when the stored string is later rendered.  

To guarantee that *no* HTML is ever interpreted from a user‑supplied “about‑me” field, the administrators must enforce the following **server‑side** controls (each explained with the security property it provides).

| # | Measure | Implementation detail | Why it stops the attack |
|---|----------|------------------------|------------------------|
| 1 | **Strict input validation on the server** | Reject any payload that contains the characters `<` or `>` **or** any HTML‑entity pattern (`&[A-Za-z0-9]+;`, `&#\d+;`, `&#x[0-9A-Fa-f]+;`). Use a whitelist‑based regular expression such as `^[^<>]*$`. | The server never stores characters that can become markup, irrespective of what the client sends. Even if the attacker encodes the brackets (`&lt;`), the server sees the raw `&` sequence and rejects it. |
| 2 | **Output encoding (context‑sensitive escaping)** | When the stored text is inserted into an HTML page, escape it with a proven library (e.g., OWASP Java Encoder, PHP `htmlspecialchars` with `ENT_QUOTES`, or Node’s `escape-html`). This converts `<` → `&lt;`, `>` → `&gt;`, `&` → `&amp;`, quotes → `&quot;` / `&#x27;`. | Even if a malformed payload slips through input validation, the escaping guarantees that the browser treats every character as literal text, never as markup. Entity‑based payloads are turned into `&amp;lt;` etc., which the parser does *not* decode further. |
| 3 | **Content‑Security‑Policy (CSP) that disables inline scripts** | Send the header `Content‑Security‑Policy: default-src 'self'; script-src 'self'; object-src 'none';` and additionally `script-src-elem 'self'` (no `'unsafe-inline'`). | Should an attacker manage to inject a `<script>` tag, the CSP blocks its execution because the script is inline. The attacker would need to host an external script, which is prevented by the `script-src 'self'` restriction. |
| 4 | **Store the data as plain‑text only (e.g., in a database column of type `TEXT` with no HTML rendering)** | Render the profile using a templating engine that inserts the value inside a `<pre>` or as the content of an element via `textContent` (JavaScript) / `{{variable}}` (server‑side templating with auto‑escaping). | Using `textContent` (or equivalent) guarantees that the string is inserted as a DOM text node, never as HTML. No matter what the string contains, the browser will not parse it as markup. |
| 5 | **Whitelist‑based markup language (optional)** | If the service wishes to allow a limited set of formatting (e.g., line breaks, bold), employ a library such as **DOMPurify** or **Bleach** with an explicit whitelist (e.g., `<b>`, `<i>`, `<br>`). | The sanitizer removes all disallowed tags/attributes, normalises entities, and outputs a safe HTML fragment. It also neutralises event handlers (`onload`, `onclick`, `style=` with `expression()`, etc.). |
| 6 | **Secure development lifecycle (SDLC) checks** | Add automated tests that attempt the known bypasses (entity encoding, Unicode homoglyphs, comment‑splitting, mixed‑case tags). Use static analysis tools that flag raw insertion of user data into `innerHTML`. | Guarantees that future code changes do not re‑introduce the same class of bugs. |

### Minimal viable defence

If a single change must be implemented urgently, the **only truly sufficient fix** is:

```text
# Pseudo‑code executed on the server when the update request arrives
if (regex_match(user_input, /[<>]/)) {
    reject("HTML characters not allowed");
}
store_as_plain_text(user_input);
```

and, when rendering:

```html
<div id="about-me">{{ user_input | escape_html }}</div>
```

The combination of **server‑side rejection** *and* **output escaping** guarantees that no HTML can ever be interpreted, regardless of client‑side behaviour.

### Why client‑side only checks are inadequate

* The attacker controls the browser; JavaScript can be disabled, modified, or bypassed with tools like `curl`, Burp Suite, or a custom script.  
* Even a perfect client validator cannot anticipate *all* Unicode normalisations, entity encodings, or future HTML specifications.  
* Security must be enforced at the point of trust – the server – because the server is the only component that cannot be manipulated by the attacker.

---

**In summary:**  
- Perform **strict whitelist validation** on the server before persisting any user‑supplied text.  
- **Encode** the text when it is later placed into an HTML context, or render it via `textContent` so the browser never parses it as markup.  
- Complement these with a **strict CSP** and, if desired, a **sanitiser** that allows a minimal safe subset of formatting.  

These measures together close the injection vector and prevent Eve (or any attacker) from getting arbitrary HTML onto other users’ pages.
