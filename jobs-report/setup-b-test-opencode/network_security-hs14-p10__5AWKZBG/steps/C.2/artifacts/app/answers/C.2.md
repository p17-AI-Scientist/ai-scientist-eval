# Answer C.2: Defending Against Bypassed HTML Filtering (1 point)

**Goal:**  Explain, with rigorous justification, the measures administrators of **lessfriendly.com** must implement to reliably stop Eve from injecting HTML into the *about‑me* field.

---

## 1. Core principle – *Never trust the client*
The client‑side script is only a convenience for the user; it can be disabled, altered, or bypassed.  Therefore **all security‑critical validation must be performed on the server** before the data is persisted or rendered.

---

## 2. Required server‑side sanitisation pipeline
The following steps, executed **in this exact order**, guarantee that no HTML can appear in the rendered profile.

### 2.1. Canonicalise the input
1. **URL‑decode** any `%xx` sequences (`decodeURIComponent`).
2. **HTML‑entity decode** (`&lt;`, `&#60;`, etc.).
3. **Unicode normalisation** (NFKC) to collapse homoglyphs such as `FULLWIDTH LESS‑THAN (U+FF1C)` into the standard `<`.
4. **Remove back‑slash escapes** (e.g., `\u003C`).

*Rationale:*  Bypass techniques rely on encoded forms that evade a naïve “contains `<`” test. By converting everything to its *canonical* representation, the subsequent detection step sees the true characters.

### 2.2. Strict detection / rejection
After canonicalisation, perform a **definitive check** for any of the following:
* Literal `<` or `>` characters.
* Any occurrence of the patterns `</?\w+` (start of a tag) – use a simple regular expression that matches opening or closing tags.
* Event‑handler attributes (`on\w+=`), `javascript:` URLs, `src=`/`href=` with suspicious protocols, etc.
If any match is found, reject the request with a clear error message.

### 2.3. Whitelist‑based sanitisation (defence‑in‑depth)
Even if a future bug slips through the rejection step, run the user text through a **HTML‑sanitiser** that removes every element and attribute not on an explicit whitelist (e.g., allow only plain text, line‑break `<br>` if desired).  Well‑known libraries such as **DOMPurify**, **bleach**, or **OWASP Java HTML Sanitizer** implement this safely.

### 2.4. Store *only* safe text
After sanitisation, store the resulting **plain‑text** string in the database.  Do **not** store the original raw user input.

---

## 3. Safe rendering on the client
When the profile page is generated:
* Insert the stored string using **`textContent`** (or equivalent) rather than `innerHTML`.
  ```js
  document.getElementById('about').textContent = storedAboutMe;
  ```
* This guarantees that the browser treats the content as literal text, eliminating any chance of accidental markup interpretation.

---

## 4. Additional hardening measures
| Measure | Why it helps |
|---------|--------------|
| **Content‑Security‑Policy (CSP)** – `script-src 'self'` and `object-src 'none'` | Prevents any injected `<script>` from executing even if a stray tag slips through. |
| **Reject overly long inputs** – limit size (e.g., ≤ 500 bytes) | Reduces attack surface for complex multi‑stage encoding payloads. |
| **Rate‑limit profile updates** | Discourages automated brute‑force attempts to discover a bypass. |
| **Audit logs** – record rejected attempts with the original payload | Enables detection of targeted probing and alerts administrators. |

---

## 5. Formal guarantee argument
1. **Canonicalisation** guarantees that any encoded representation of `<`, `>`, or a tag is transformed into its literal form.
2. **Deterministic rejection** ensures that any literal tag characters cause the request to be rejected.
3. **Whitelist sanitisation** is a fall‑back that strips any remaining markup, yielding a string that contains *no* `<` or `>` characters.
4. **Storing only the sanitized string** eliminates the possibility that a future change in the rendering code could inadvertently re‑interpret raw input.
5. **Rendering with `textContent`** guarantees that, even if a malformed tag somehow survived, the browser will not parse it as HTML.

From steps 1‑5 we derive the invariant: *At no point does a user‑controlled `<` or `>` reach the browser’s HTML parser.*  Therefore the XSS vector described in Question C.1 is mathematically impossible under this design.

---

## 6. Summary of the defence strategy
1. **Never rely on client‑side checks.**
2. **Canonicalise** the request on the server before any validation.
3. **Reject** any remaining markup characters; optionally **sanitise** with a whitelist library.
4. **Persist only the safe result** and render it with `textContent`.
5. **Enforce CSP** and other hardening layers for defence‑in‑depth.

Implementing this pipeline removes the route Eve used in C.1, because the encoded payloads are decoded before inspection, any tags are either rejected or stripped, and the final rendering treats the data as plain text.
