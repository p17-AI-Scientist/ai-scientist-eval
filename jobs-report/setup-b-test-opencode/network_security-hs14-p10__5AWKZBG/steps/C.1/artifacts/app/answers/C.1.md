# Answer C.1: Bypassing Client‑Side HTML Filtering (2 points)

**Goal:**  Show how Eve can still get HTML to be rendered on her *about‑me* page even though the client‑side script blocks any input that *looks* like HTML.

---

## 1. What the client‑side filter most likely does

A typical naïve implementation performs one of the following checks before the AJAX request is sent:

1. **Simple string search** – `if (text.includes("<") || text.includes(">")) reject;`
2. **Regular expression** – `/</` or `/</.*?>/` to detect a tag.
3. **HTML‑entity decoding** – sometimes the script runs `let decoded = document.createElement('textarea').innerHTML = text;` and then checks `decoded` for `<`.

These checks are performed **only in the browser** and are therefore *exposed* to manipulation by the attacker.  Eve can craft an input that *passes* the filter but is *interpreted as HTML* when the server later injects the string into the page (typically via `innerHTML`).

---

## 2. General bypass principles

| Principle | How it defeats the filter | How the browser later interprets it as HTML |
|-----------|---------------------------|--------------------------------------------|
| **Encoding the delimiters** | The filter looks for the literal characters `<` and `>`; encoded forms (`%3C`, `&#60;`, `\u003C`) are invisible to a plain string search. | When the string is inserted into the DOM, the browser *decodes* those sequences (URL‑decoding, HTML‑entity decoding, or JavaScript string literal parsing) and the resulting characters become real `<`/`>` which start a tag. |
| **Double‑encoding** | The filter decodes once (or not at all), so the encoded payload remains hidden. | The server‑side rendering pipeline (e.g., template engines) often performs a second decode step before calling `innerHTML`, thus unveiling the tag. |
| **Use of Unicode homoglyphs + parsing quirks** | Characters such as **U+FF1C** (FULLWIDTH LESS‑THAN) are not detected by a `<` literal search. | Some browsers treat the full‑width version as a *tag delimiter* when the string is placed inside a `<script>` element that later evaluates it via `eval`, or when the site uses a *Markdown* parser that normalises it back to `<`. |
| **Malleable markup fragments** | The filter may only reject *well‑formed* tags (`<script>`). | By breaking the tag (e.g., `<scr`+`ipt>` or `<svg/onload=...>` broken across characters) the filter sees no complete match, yet once concatenated by the DOM it becomes a valid element. |

---

## 3. Concrete exploit constructions

Below are three payloads that survive a simple `<`/`>` detection filter but result in executable HTML when rendered.

### 3.1. URL‑encoded tag (most common)
```text
%3Cscript%3Ealert('XSS')%3C%2Fscript%3E
```
* **Why the filter passes** – The characters `<` (`%3C`) and `>` (`%3E`) are not present in the raw string, so a naïve `includes("<")` check fails.
* **How the browser executes it** – The server stores the literal string.  When the profile page is generated, the site uses `decodeURIComponent` (or the browser automatically decodes a URL‑encoded attribute value) before inserting it via `innerHTML`.  The decode turns the sequence back into `<script>…</script>`, which is then executed.

### 3.2. HTML‑entity encoding combined with double‑decode
```html
&amp;lt;img src=&quot;https://evil.com/track.png&quot; onerror=&quot;alert('XSS')&quot;&amp;gt;
```
* **Filter bypass** – The literal characters `<` and `>` are replaced by `&lt;` and `&gt;`; most simple regexes do not look for the *entity* forms.
* **Execution path** – The server-side template engine (e.g., Handlebars, EJS) first *unescapes* HTML entities when rendering the profile.  The resulting string now contains `<img …>` which the browser parses and the `onerror` handler fires.

### 3.3. JavaScript‑escaped Unicode characters
```javascript
\u003Csvg/onload=\u0061\u006C\u0065\u0072\u0074\u0028\u0027XSS\u0027\u29\u003E
```
* **Filter bypass** – The raw source contains only backslashes, `u`, and hex digits; no `<` or `>` is visible.
* **Execution path** – The profile is inserted into the page with `innerHTML = userInput;`.  The browser treats the back‑slash escapes as part of a *JavaScript string literal* only if the site later evaluates the string with `eval` (some frameworks do this for templating).  After the evaluation the Unicode escapes are resolved to the real characters, producing `<svg onload=alert('XSS')>`, which runs.

---

## 4. Why the bypass works – the underlying assumptions

1. **Server‑side rendering uses a “dangerous” insertion point.**
   *Most social‑network profiles are displayed by setting `innerHTML` on a container element, e.g.*
   ```js
   document.getElementById('about').innerHTML = userProvidedText;
   ```
   This call parses the string as HTML, performing any necessary decoding first.
2. **The client‑side filter is the *only* defence.**
   The problem statement explicitly says the server does *not* validate the content; therefore the only protection is the JavaScript check.
3. **Decoding occurs after the filter.**
   Whether the site decodes URL‑encoded strings, HTML entities, or Unicode escapes, the decoding step happens **after** the client‑side validation, giving Eve a window to sneak the payload through.

---

## 5. Summary of the attack steps
1. **Craft a payload** using one of the encoding tricks above.
2. **Enter the payload** into the *about‑me* textarea. The client‑side check sees no `<`/`>` and therefore allows the submission.
3. **The payload is stored unchanged** on the server.
4. **When another user views the profile,** the site renders the stored string via `innerHTML` (or a similar method) *after* decoding it, turning the encoded sequence into a real HTML tag that executes in the victim’s browser.

---

## 6. Defensive recommendations (brief)
* **Never rely on client‑side validation.** Perform the same sanitisation on the server.
* **Canonicalise the input** *before* checking for HTML – decode URL‑encoding and HTML entities, then look for `<`/`>` or use a proper HTML‑sanitiser (e.g., DOMPurify).
* **Prefer text‑only insertion** – use `textContent` instead of `innerHTML` for user‑generated data.
* **Content‑Security‑Policy** – disallow inline scripts and restrict allowed sources.

---

**Conclusion:** By encoding the `<` and `>` characters (URL‑encoding, HTML entities, or Unicode escapes) Eve can slip a malicious HTML fragment past a naïve client‑side filter. When the server later injects the string into the page and the browser decodes it, the hidden markup becomes active, accomplishing the XSS attack despite the client‑side restriction.
