# Question C.1 – Bypassing Client‑Side HTML Blocking (2 points)

**Goal:**  Explain how Eve can still store HTML in her *about‑me* field even though the client‑side script refuses to send any input that it detects as containing HTML.

---

## 1.  The protection that is in place

* When the user clicks **Update**, a JavaScript function scans the text of the *about‑me* textarea.
* If the scan finds **HTML‑looking syntax** (e.g., the characters `<` and `>` forming a tag) the function aborts the request and shows an error message.
* The check is performed **only in the browser** – there is no server‑side sanitisation mentioned.

Thus the protection is **defensive only** and can be evaded by any technique that prevents the scan from seeing the HTML *or* makes the scan conclude that the input is safe while the server still treats it as HTML.

---

## 2.  Attack vectors that defeat the client‑side check

| Attack vector | Why the client‑side filter fails | How the HTML reaches the server (and later the victim) |
|---------------|----------------------------------|-------------------------------------------------------|
| **A. Disable or modify the JavaScript validation** | The validation runs in the browser; Eve controls her own browser. By turning off JavaScript or editing the script, the check never executes. | Eve can issue a raw HTTP POST (via cURL, Postman, browser dev‑tools “Network → Edit & Resend”, or a custom userscript) that contains the exact HTML she wants. The server stores it unchanged because it does no secondary validation. |
| **B. Encode the tags using character references** | A naïve filter usually looks for literal `<` and `>` characters. HTML entities such as `&lt;script&gt;alert(1)&lt;/script&gt;` are not matched, so the script thinks the input is safe. | When the stored text is later rendered, the browser decodes the entities back to `<script>…</script>` and executes the payload (DOM‑based XSS). |
| **C. Use Unicode homoglyphs / zero‑width characters** | The filter may test the byte pattern `<` and `>`. If Eve inserts a *look‑alike* character, e.g. **U+FF1C** (FULLWIDTH LESS‑THAN SIGN) or inserts a zero‑width space **U+200B** between the characters (`<​script>`), the regular expression does not match. | Modern browsers treat many of these characters as equivalent to `<`/`>` when parsing HTML, so the markup is still interpreted as a tag when the page is rendered. |
| **D. Split the tag across two form fields or submissions** | If the validation only inspects a single textarea, Eve can store the first half of the tag in the *about‑me* field and the second half in another editable field (e.g., *status*, *signature*) that is not checked, or in a later edit. | The server concatenates the two values when displaying the profile, reconstructing a complete `<script>` element that runs in the victim’s browser. |
| **E. Use a **data URL** or **javascript:** URL in a safe attribute** | The filter may only reject tags, not attribute values. Eve can supply a normal‑looking tag such as `<a href="javascript:alert(1)">click</a>` where the `<` is escaped (`&lt;`) but the `href` contains the malicious scheme. If the page later performs `innerHTML = userInput`, the attribute is interpreted and the script runs. | The HTML is still stored as text; when inserted into the DOM it becomes an active link that executes JavaScript on click or on page load (if `onload` is used). |

---

## 3.  Detailed example – disabling the validation

1. **Open the profile edit page** in a browser with developer tools.
2. **Locate the JavaScript file** that contains the validation routine (e.g., `profile.js`).
3. **Patch the function** in the console:
   ```js
   // Original function (simplified)
   function validateAbout(text) {
       if (/<[^>]*>/.test(text)) { alert('HTML not allowed'); return false; }
       return true;
   }
   // Replace with a stub that always returns true
   window.validateAbout = () => true;
   ```
4. **Enter any HTML** (e.g., `<img src="https://evil.example.com/track.png">`).
5. **Press Update** – the client now thinks the input is safe and sends the request.
6. The server stores the raw HTML because it never performed sanitisation.
7. When another user visits Eve’s profile, the `<img>` element is rendered and the request to the attacker's server is issued, leaking the visitor’s cookies or simply generating ad revenue.

---

## 4.  Why the attack is feasible (formal reasoning)

| Premise | Reasoning |
|---------|-----------|
| **P1**: The only defence is a client‑side script that checks the textarea for `<`/`>` characters. | Stated in the problem description. |
| **P2**: Client‑side code runs under the control of the user’s browser. | Fundamental property of web browsers – the user can disable, modify, or bypass any JavaScript. |
| **P3**: The server does **not** re‑validate the received text before persisting it. | Implied by the description – otherwise the client‑side check would be redundant. |
| **C1** (from P1‑P3): If Eve can make the browser send a request that contains HTML, the server will store it unchanged. |
| **P4**: HTML entities (`&lt;`, `&gt;`) or Unicode homoglyphs are not recognised by a naïve `<[^>]*>` regular expression. | Common implementation mistake. |
| **C2** (from P4): Eve can encode the tags so the validation passes while the browser still interprets them as markup when the stored text is later inserted via `innerHTML`. |
| **Conclusion**: Eve can include HTML in her profile despite the client‑side check, by either (a) bypassing the check altogether or (b) feeding the filter an encoded version that later becomes active HTML. |

---

## 5.  Short, practical payloads

*Using character‑reference encoding*:
```text
&amp;lt;script&amp;gt;alert('XSS')&amp;lt;/script&amp;gt;
```
*Using a zero‑width space* (copy‑paste the invisible character between `<` and `s`):
```html
<​script>alert('XSS')</script>
```
*Using a disabled‑JS browser* (any raw HTML works after disabling JavaScript). 

---

**Therefore, by either disabling/modifying the client‑side validator, by encoding the markup, or by exploiting imperfect detection (Unicode tricks, attribute‑only payloads), Eve can still embed HTML content in her profile on `lessfriendly.com`.**