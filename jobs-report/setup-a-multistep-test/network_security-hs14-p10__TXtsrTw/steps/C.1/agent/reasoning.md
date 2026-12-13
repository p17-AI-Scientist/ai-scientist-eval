We need to answer how Eve can bypass client-side validation that blocks HTML. Techniques: encoding, Unicode homoglyphs, using DOM-based XSS via event handlers? But HTML not allowed, client-side script checks text before sending. Could use Unicode characters that look like < > but not actual < >, then server may render as HTML? If server later renders without escaping, you could break out. Or use UTF-7 encoding, base64, data URIs? Or use CSS injection? Or use browser quirks: use malformed tags that pass naive detection but still parsed, e.g., using "<scr"+"ipt>" split string which passes detection? If check is naive looking for "<" and ">", could use HTML entities: `&lt;script&gt;` will be decoded by browser? Usually not automatically unless innerHTML is set. If the site uses innerHTML to render, entities will be interpreted. So encode HTML using character references that bypass detection but later interpreted.

Another method: use Unicode line separator \u2028 or \u2029 that can break JSON? Or use markdown that renders to HTML (if server later processes markdown). Also, upload external resources like image with onerror attribute? If client checks for < and > but doesn't block attribute injection in other tags like `<svg/onload=...>` but it would have <.

Maybe use `javascript:` URL? If an `<a href="javascript:...">` but still has <.

If script checks only for "<" and ">" characters, you could use HTML encoded via `%3C` (URL encoded) which is decoded by server before rendering. Or use HTML entities `&#60;` which are less-than sign. Then server may decode them.

So answer: use Unicode encoding, use HTML entity encoding, or exploit broken sanitization.

Write rigorous reasoning.