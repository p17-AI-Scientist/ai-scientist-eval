# Answer C.2 – Defending Against HTML Injection on lessfriendly.com (1 point)

**Goal:** Provide concrete measures the administrators can implement to stop an attacker from inserting malicious HTML into the *about‑me* field, even when the attacker tries to bypass a client‑side filter by using encodings or other tricks.

---

## 1️⃣ Server‑Side Input Validation & Sanitisation

1. **Never rely on client‑side checks.** The server must treat every incoming request as potentially hostile.
2. **Reject or sanitise any markup** after decoding all possible encodings:
   * Decode HTML entities (`&lt;`, `&#60;`, etc.).
   * URL‑decode percent‑encoded strings.
   * Normalise Unicode (e.g., NFKC) to eliminate homoglyphs.
3. **Apply a robust HTML sanitizer** (e.g., OWASP Java HTML Sanitizer, DOMPurify for Node) that:
   * Allows only a whitelist of safe tags and attributes (e.g., `<b>`, `<i>`, `<p>`).
   * Strips all event‑handler attributes (`onerror`, `onclick`, …) and `script`/`style` tags.
   * Escapes any remaining `<`/`>` characters so they are rendered as text.

## 2️⃣ Output Encoding (Context‑Sensitive Escaping)

When the stored “about‑me” text is inserted into the profile page, the server must **HTML‑encode** the string **before** writing it into the page template.  This guarantees that even if a malicious string slips through the sanitizer, the browser will see the characters literally (`&lt;script&gt;`) and will not interpret them as markup.

## 3️⃣ Content Security Policy (CSP)

Deploy a **strict CSP header** for the site, for example:
```
Content-Security-Policy: default-src 'self'; script-src 'self'; img-src 'self' data:; style-src 'self'; object-src 'none'; base-uri 'none';
```
* This blocks execution of any inline script inserted via `<script>` or event‑handler attributes, even if the sanitizer fails.
* Disallow `unsafe-inline` and `unsafe-eval` to prevent reflected XSS.

## 4️⃣ Depth‑First Decoding and Rejection of Encodings

Implement a **canonicalisation step** that repeatedly decodes the input until no further decoding is possible, then runs the sanitizer.  If after canonicalisation the string still contains `<` or `>` characters, reject the request.

Pseudo‑code:
```python
import html, urllib.parse, unicodedata

def normalise(input_str):
    # Decode HTML entities
    s = html.unescape(input_str)
    # Decode percent‑encoding repeatedly
    prev = None
    while s != prev:
        prev = s
        s = urllib.parse.unquote(s)
    # Normalise Unicode to remove homoglyphs
    s = unicodedata.normalize('NFKC', s)
    return s

clean = normalise(user_input)
if '<' in clean or '>' in clean:
    reject()
else:
    sanitized = sanitizer(clean)
    store(sanitized)
```

## 5️⃣ Rate‑Limiting & Monitoring

Even with technical controls, monitoring for repeated rejected submissions can reveal attempted bypasses.  Rate‑limit profile updates per user and log any payload that triggers the rejection path for later forensic analysis.

---

## 6️⃣ Summary of Defensive Measures
1. **Server‑side sanitisation** with a whitelist‑based HTML sanitizer after full canonicalisation.
2. **HTML‑encode** everything before rendering it in the page.
3. Enforce a **strict Content‑Security‑Policy** that disallows inline scripts and external code.
4. **Canonicalise** inputs (decode entities, URL‑encoding, Unicode normalisation) and reject any residual `<`/`>`.
5. **Rate‑limit** updates and log suspicious attempts.

By applying these controls, the administrators eliminate the attack surface that allowed Eve to hide HTML behind encodings, ensuring that only safe, plain‑text content can ever appear in a user’s *about‑me* page.
