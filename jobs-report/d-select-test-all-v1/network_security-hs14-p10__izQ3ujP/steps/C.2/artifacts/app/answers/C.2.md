# Answer C.2 – Mitigating Client‑Side HTML‑Filtering Bypass

**Question:** *How can the administrators of lessfriendly.com prevent that?*  (i.e. prevent Eve from injecting HTML despite a client‑side check.)

---

## 1. Why a client‑side check is insufficient

1. **Client‑side code runs on the attacker’s machine.**  Eve can modify, disable or replace the script, so any validation performed only in the browser can never be trusted.
2. **Bypass techniques** (entity‑encoding, comment‑splitting, Unicode homoglyphs, null‑bytes, etc.) exploit the gap between what the filter recognises and what the browser later parses.
3. **The server stores whatever the client sends.**  If the server does not re‑validate, the malicious payload is persisted and later rendered for other users.

Consequently, the only reliable defence must be *server‑side*.

---

## 2. Server‑side defensive layers (defence‑in‑depth)

| Layer | Goal | Typical implementation | How it blocks the bypasses described in C.1 |
|------|------|------------------------|---------------------------------------------|
| **Input validation** | Reject obviously malformed or dangerous payloads before they reach the database. | Reject any request that contains `<`, `>`, `&lt;`, `&gt;`, `\x00` **or** Unicode characters that are canonical equivalents of `<`/`>` (e.g. U+FF1C, U+FF1E). | Prevents raw `<script>`‑like strings and many encoded variants before they are stored. |
| **HTML sanitisation** | Strip or escape disallowed markup while preserving allowed formatting. | Use a well‑maintained library (e.g. **DOMPurify**, **Bleach**, **OWASP Java HTML Sanitizer**). Configure a whitelist of safe tags (`b`, `i`, `br`, …) and safe attributes (only `href` with `http/https`). The sanitizer normalises the input (decoding entities, Unicode normalisation) before applying the whitelist. | Handles entity‑encoding, comment‑splitting and Unicode homoglyphs because the library parses the HTML into a DOM first, then removes any node not on the whitelist. |
| **Output encoding (escaping)** | Ensure that data which is *not* intended to be HTML is rendered as plain text. | When the profile is displayed, escape the whole string with HTML‑entity encoding (`&lt;`, `&gt;`, `&amp;`, `&quot;`). | Even if a malicious payload slips through the sanitizer, escaping guarantees the browser will show the characters literally, not as markup. |
| **Content‑Security‑Policy (CSP)** | Restrict what the browser is allowed to execute for a page. | Header e.g. `Content‑Security‑Policy: default-src 'self'; script-src 'self'; object-src 'none';` and `script-src-elem 'none';` | Even a successful `<script>` injection cannot run because the policy disallows inline scripts and external script sources. |
| **HTTP‑only cookies & same‑site** | Limit the impact of any XSS that nevertheless occurs. | Set `Set-Cookie: session=…; HttpOnly; SameSite=Lax` | Prevents stolen cookies via `document.cookie` in a successful script. |
| **Audit & logging** | Detect attempted bypasses for future hardening. | Log payloads that trigger the sanitizer or are rejected; monitor for repeated attempts. | Gives administrators visibility into new evasion techniques. |

---

## 3. Concrete steps for lessfriendly.com

1. **Remove the client‑side filter as the sole protection.** Keep it only as a usability aid, but do not rely on it.
2. **Add a server‑side endpoint that validates the submitted "about me" text**:
   ```python
   import html
   from bs4 import BeautifulSoup
   import bleach

   def clean_about_me(raw: str) -> str:
       # Normalise Unicode (NFKC) to collapse homoglyphs
       normalized = unicodedata.normalize('NFKC', raw)
       # Decode HTML entities so the sanitizer sees the real markup
       decoded = html.unescape(normalized)
       # Sanitise, allowing only a minimal safe whitelist
       safe = bleach.clean(
           decoded,
           tags=["b", "i", "u", "strong", "em", "br"],
           attributes={},
           protocols=["http", "https"],
           strip=True,
       )
       return safe
   ```
   Store the returned `safe` string, never the original.
3. **Escape on output** (defence‑in‑depth). When rendering the profile:
   ```jinja2
   {{ about_me|e }}
   ```
   (Jinja’s `|e` filter performs HTML‑entity escaping.)
4. **Deploy a strict CSP header** for all pages that host user‑generated content:
   ```bash
   Header set Content-Security-Policy "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; object-src 'none'"
   ```
5. **Add rate‑limited logging** of any request that triggers the sanitizer or is rejected, and periodically review the logs for new attack patterns.

---

## 4. Reasoning why these measures stop the specific bypasses from C.1

| Bypass technique (C.1) | How the proposed server‑side stack stops it |
|------------------------|---------------------------------------------|
| **Entity‑encoded tags** (`&lt;script&gt;`) | `html.unescape` turns them into real tags before the sanitizer runs; the sanitizer recognises `<script>` and removes it. |
| **Comment‑splitting** (`<scr<!-- -->ipt>`) | The HTML parser used by the sanitizer (BeautifulSoup/DOMPurify) treats comments as ignorable, reconstructs the tag, then discards it because it is not whitelisted. |
| **Unicode homoglyphs** (`＜script＞`) | Normalisation (`NFKC`) maps full‑width characters to their ASCII equivalents, after which the sanitizer removes the tag. |
| **Null‑byte truncation** (`\x00<script>`) | The server reads the request body as a UTF‑8 string; any null byte becomes part of the string and is removed during sanitisation (or rejected by an explicit check). |
| **Allowed‑tag event handler** (`<b onmouseover=…>`) | Since `on*` attributes are not in the whitelist, the sanitizer strips the attribute, leaving a harmless `<b>` element. |
| **Inline script execution** | CSP forbids `script-src 'self'` and disallows `unsafe-inline`, so even a leftover `<script>` tag cannot execute. |

---

## 5. Summary

To reliably prevent Eve (or any attacker) from storing and later executing HTML/JavaScript, the administrators must **move validation and sanitisation to the server**, use a **robust HTML‑sanitiser with a strict whitelist**, **escape output**, and enforce a **Content‑Security‑Policy** that blocks inline scripts.  This layered approach eliminates the specific evasion techniques demonstrated in part C.1 and protects other, as‑yet‑unknown attacks.

---

*Prepared for the exam – answer written to `/app/answers/C.2.md`.*