---
name: HTML bypass client-side filter
description: Eve can embed HTML in her profile despite client‑side checks by sending crafted HTTP requests directly to the server or using encoding tricks that evade simple regex filters.
type: project
category: common_pitfall
keywords:
  - "client-side validation bypass"
  - "HTML injection via curl"
  - "XSS bypass techniques"
  - "lessfriendly.com profile attack"
  - "evil.com payload host"
  - "HTML bypass"
usage_scenarios:
  - "Explain how a stored XSS can be delivered when UI sanitisation is only client‑side"
  - "Show methods to submit malicious HTML without using the web form"
---
Eve can still include HTML content in her *about‑me* field on **lessfriendly.com** even though the client‑side script blocks any text containing `<` or `>` characters.

**Bypass techniques**
1. **Direct HTTP request** – Use tools such as `curl`, Postman, or a custom script to POST the raw payload to the profile‑update endpoint, supplying a valid session cookie. The server receives the data unchanged because it performs no server‑side sanitisation.
2. **Developer‑tools replay** – Capture the request in the browser’s Network tab, edit the form‑data to contain `<script>…</script>`, and resend. This skips the original validation logic.
3. **Intercepting proxy** – Tools like Burp Suite or OWASP ZAP can modify the outbound request body after the client‑side script has run, inserting the malicious HTML before it reaches the server.
4. **Alternative API endpoint** – If the site offers a JSON API (e.g., `POST /api/v1/users/me/about`), send a JSON body with the HTML payload; the UI validation may not apply to this route.
5. **Encoding tricks** – When the filter only checks for raw `<`/`>` characters, encoded forms such as `&lt;script&gt;…&lt;/script&gt;` or Unicode full‑width variants (`＜script＞`) may pass the filter but later be normalised by the server or browser into executable tags.
6. **Fragmented tags** – Splitting the tag across lines or inserting null bytes (`<scr\0ipt>`) can evade simple regex filters while still being parsed as a script tag by the browser.

All these methods deliver the malicious HTML to the server, where it is stored and later rendered for other users, recreating the stored XSS vulnerability described in earlier questions.
