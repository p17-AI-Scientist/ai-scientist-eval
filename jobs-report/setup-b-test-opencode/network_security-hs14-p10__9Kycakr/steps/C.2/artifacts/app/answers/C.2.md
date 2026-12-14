# Answer C.2: Server‑Side Defences to Block HTML Injection (1 point)

**Goal:**  Provide a rigorous, exam‑style recommendation for how the administrators of `lessfriendly.com` can ensure that *no* HTML (and consequently no script) can be stored in a user’s *about‑me* field, even when an attacker tries to bypass client‑side checks.

---

## 1. Enforce **server‑side** validation and sanitisation
### 1.1 Reject any `<` or `>` characters after normalisation
```text
input = normalizeUnicode(input)          // NFC/NFKC form
if (input.includes('<') || input.includes('>')) {
    reject(400, "HTML tags are not allowed");
}
```
* **Why it works:**  Normalising the string eliminates alternative representations (e.g., full‑width characters, homoglyphs) that could otherwise be interpreted as `<`/`>` after decoding.  The check runs on the *exact* bytes that will be stored, so any encoding tricks (URL‑encoding, Unicode escapes, HTML entities) are already expanded and therefore caught.

### 1.2 Use an **HTML‑escaping output encoder**
If the application must store the raw text (to preserve user‑entered characters such as `<` in a poem), the server must escape it whenever it is rendered:
```js
function escapeHTML(str) {
  return str.replace(/[&<>"]/g, c =>
    ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
}
// When building the profile page:
profileDiv.innerHTML = escapeHTML(storedAboutMe);
```
* **Why it works:**  Even if a malicious user manages to store `<script>` tags, the escaping converts them to harmless text (`&lt;script&gt;`).  This guarantees that the browser never interprets them as markup.

---

## 2. Adopt a **whitelist‑based markup language** (optional)
If the site wants to allow a subset of safe formatting (e.g., line breaks, bold), it should:
1. Accept the input **as plain text**.
2. Parse it with a well‑tested library (e.g., *Markdown-it* with the *sanitize* plugin) that only produces a predefined safe HTML subset.
3. Reject or strip any element/attribute not on the whitelist (no `<script>`, no `on*` event attributes, no `style` with `url()`).
* This approach confines the attack surface to the library’s guarantees rather than relying on ad‑hoc regexes.

---

## 3. Defence‑in‑depth measures
| Measure | Description | Security impact |
|---------|-------------|-----------------|
| **Content‑Security‑Policy (CSP)** header with `script-src 'self'` and `object-src 'none'` | Limits where scripts can be loaded from. Even if an attacker injects a `<script>` tag, the browser will block its execution unless it points to the same origin. | Reduces the payoff of a successful XSS to *display* only.
| **SameSite cookies** (`SameSite=Lax` or `Strict`) | Prevents CSRF‑style abuse that could otherwise combine with XSS to hijack sessions. | Mitigates impact of any residual XSS.
| **Subresource Integrity (SRI)** for any allowed external scripts | Guarantees that only the expected script file runs, preventing an injected `<script src="evil.js">` from loading malicious code. | Blocks attacker‑controlled external script inclusion.
| **Static analysis / security testing** | Run automated scans that look for reflected or stored XSS patterns in the codebase. | Detects missing sanitisation before deployment.

---

## 4. Formal reasoning why these steps close the loophole
1. **Client‑side checks are non‑authoritative** – they can be bypassed by a determined attacker (e.g., by sending a crafted request directly).  Therefore the *only* security guarantee must come from the server.
2. **Server‑side normalisation + character rejection** eliminates every possible representation of literal `<`/`>` *before* persistence, covering Unicode tricks, URL‑encoding, and escape sequences.
3. **Escaping on output** provides a second line of defence: even if a future bug allows a forbidden character to be stored, the rendering step transforms it into harmless text, guaranteeing that no HTML is ever parsed by the browser.
4. **Whitelisting** reduces the grammar to a mathematically provable safe subset; anything outside the grammar is rejected, so no malicious markup can be produced.
5. **CSP and related headers** limit the effect of any accidental XSS that slips past the above checks, ensuring that the browser’s execution engine cannot load or run attacker‑controlled scripts.

By combining **authoritative input validation**, **output encoding**, **restricted markup generation**, and **runtime browser policies**, the administrators can provably prevent the inclusion and execution of HTML in the *about‑me* field.

---

**Conclusion:**  The administrators should (1) perform strict server‑side normalisation and reject `<`/`>` characters, (2) escape user content when rendering, (3) optionally use a safe markup whitelist, and (4) reinforce the defence with CSP and related headers.  These measures collectively block all the bypass techniques described in Answer C.1, ensuring that HTML cannot be stored or executed in user profiles.
