**/app/answers/C.1.md**

---

## How Eve can still inject HTML when the client‑side script blocks it  

### 1. Threat model recap  

* The **only protection** is a **client‑side validation routine** that runs **before** the text is sent to the server.  
* The routine “detects HTML content” – in practice this usually means a **simple pattern match** for the characters “`<`” and “`>`” (or a regular expression that looks for typical tags).  
* The server **does not re‑validate** the data; it stores the raw string and later injects it into a page using something like `innerHTML`, a templating engine, or a markdown‑to‑HTML converter.  

Because the check is **performed on the user’s browser**, Eve can **bypass it** by submitting data that:

1. **passes the naïve test** (contains no literal `<`/`>` that the script recognises), **and**  
2. **is interpreted as HTML by the browser** when the stored string is later rendered server‑side.

The following techniques achieve exactly that.

---

### 2. Encoding tricks that evade a naïve `<`/`>` filter  

| Technique | What Eve sends (escaped form) | Why the client‑side filter passes | How the server‑side rendering turns it into executable HTML |
|-----------|------------------------------|-----------------------------------|------------------------------------------------------------|
| **HTML character entities** | `&lt;script&gt;alert(document.cookie)&lt;/script&gt;` | The filter scans the raw characters; it sees only `&`, `l`, `t`, `;` … – no literal `<` or `>` → **no error**. | When the stored string is inserted into the page with `innerHTML` (or rendered through a templating engine that does entity decoding), the entities are **decoded** to `<script>…</script>` and executed. |
| **Numeric entities** (decimal or hex) | `&#60;svg/onload=alert(1)&#62;` or `&#x3C;svg/onload=alert(1)&#x3E;` | Same reason as above – no plain angle brackets. | The HTML parser resolves numeric entities to the corresponding characters, producing a valid `<svg>` element with an `onload` handler that runs. |
| **URL‑encoded payload** (if the server later decodes the value) | `%3Cimg%20src=x%20onerror=alert(1)%3E` | The client sees only `%`, `3`, `C`, … – not `<`. | If the server applies `decodeURIComponent` (or similar) before rendering, the payload becomes `<img src=x onerror=alert(1)>`. |
| **Mixed encoding** (entity inside an attribute) | `<div data‑info="&lt;iframe src='javascript:alert(1)'>">` (only the attribute value is encoded) | The filter may only look for `<` **outside** quotes, so the encoded `<` inside the attribute passes. | When the page is rendered, the attribute value is **decoded** by the browser when the element is parsed, creating an `<iframe>` element that executes the payload. |

*Rationale*: The check is **syntactic**, not semantic. It does not understand that `&lt;` will later be turned into a `<` by the HTML parser.

---

### 3. Exploiting browser‑level parsing quirks  

Even if the filter is a *regular expression* that tries to catch common tags (e.g., `/\<\s*script/i`), Eve can *obfuscate* the tag name so that the regex fails but the parser still recognises it.

| Technique | Example payload | Why the regex fails | How the browser still parses it |
|-----------|----------------|---------------------|---------------------------------|
| **Unicode homoglyphs** (similar‑looking characters) | `\uFF1Cscript\uFF1Ealert(1)\uFF1C/script\uFF1E` (full‑width « `<` and `>` ) | The characters are not the ASCII `<`/`>` the regex expects → **no match**. | Modern browsers **normalize** full‑width punctuation to the standard ASCII equivalents during tokenisation, so the element becomes `<script>alert(1)</script>`. |
| **Broken tag split with comments** | `<!-- --> <scr` + `ipt>alert(1)</scr` + `ipt>` | The regex that looks for the whole word “script” in one match does not see it because the tag name is split across two strings. | When the HTML is assembled (e.g., the server concatenates the stored string), the comment is ignored and the two fragments form a valid `<script>` element. |
| **Capitalisation tricks with HTML5 tag parsing** | `<ScRiPt>alert(1)</ScRiPt>` | If the filter only checks lower‑case `<script>` it will miss mixed‑case variants. | HTML tag names are **case‑insensitive**, so the browser still executes the script. |

These methods rely on the **difference between what the validator looks for** (plain ASCII patterns) and **what the HTML parser accepts** (Unicode normalisation, case‑insensitivity, comment removal).

---

### 4. Bypassing *client‑side only* enforcement altogether  

Because the validation occurs **only in the browser**, Eve can **circumvent it entirely** by:

1. **Disabling or tampering with the JavaScript** (e.g., using the browser’s developer tools, a userscript manager, or a proxy) so the validation never runs.  
2. **Submitting the payload via an alternative channel** that does not invoke the client‑side script (e.g., using `curl` or a custom HTTP client to POST directly to the update endpoint).  

*Why this works*: The server trusts the client to perform the check; if the attacker can send a request that bypasses the JavaScript, the server will accept any string, including raw `<script>` tags.  

Even though the problem statement emphasises “the script checks the text before sending”, the *correct defensive stance* is **server‑side validation**. Eve’s ability to edit the request demonstrates that client‑side checks are insufficient.

---

### 5. Summary of the attack flow  

1. **Eve crafts a payload** using one of the encoding/obfuscation techniques above – it contains **no literal `<`/`>`** that the validation script recognises.  
2. **The client‑side validator** scans the text, finds nothing suspicious, and allows the request to be sent.  
3. **The server stores the raw string** unchanged.  
4. **When another user visits Eve’s profile**, the server inserts the stored string into the page (e.g., via `innerHTML`).  
5. **The browser parses the string**, decodes the entities/unicode, and constructs real HTML elements that execute the attacker‑controlled JavaScript.  

Thus, **Eve can still include HTML** by exploiting the mismatch between *syntactic* client‑side checks and *semantic* HTML parsing, or by completely sidestepping the client validator. The root cause is the **absence of server‑side sanitisation**.
