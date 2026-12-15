**Answer to Question C.2**  
*How can the administrators of lessfriendly.com prevent that?*  

---

### 1. Never trust client‑side validation  

The check performed by the JavaScript code that runs in the browser can be circumvented trivially:

* an attacker can disable JavaScript,  
* edit the page with the browser’s developer tools, or  
* craft a raw HTTP request (e.g., with `curl` or Burp Suite) that bypasses the script entirely.

Therefore the **only reliable defense** is to enforce the “no‑HTML” rule on the server side, where the attacker cannot tamper with the validation logic.

---

### 2. Server‑side input validation / sanitisation  

When the server receives the *about‑me* field it must:

1. **Validate** that the submitted string contains no markup.  
   - A simple regular‑expression whitelist can be used, e.g. `^[^<>]+$`, which rejects any `<` or `>` characters.  
   - More robustly, use a proper HTML parser (e.g., OWASP Java HTML Sanitizer, DOMPurify in a Node environment) to detect and strip any tags or attributes.

2. **Sanitise / escape** the value before storing or rendering it.  
   - If for any reason the input is stored unchanged, the server must HTML‑encode (replace `<` → `&lt;`, `>` → `&gt;`, `&` → `&amp;`, `"` → `&quot;`, `'` → `&#x27;`) it when sending the page to the client.  
   - This guarantees that even if a malicious string slips through the validator, it will be displayed as literal text rather than being interpreted as markup.

If the validation fails, the server should return an error response (e.g., HTTP 400) and **must not** store the submitted value.

---

### 3. Defense‑in‑depth: Content‑Security‑Policy (CSP)

Even with perfect server‑side sanitisation, a mis‑configuration could expose a flaw. Adding a CSP header restricts what the browser is allowed to execute:

```http
Content‑Security‑Policy: default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'none';
```

* `script-src 'self'` blocks inline scripts and external scripts from other origins, preventing an attacker from executing injected JavaScript even if a tag somehow reaches the client.  
* `object-src 'none'` stops `<object>`/`<embed>`‑based attacks.  

CSP is a *second line* of defence that mitigates the impact of any residual injection.

---

### 4. Additional hardening (optional but recommended)

| Measure | Reason |
|---------|--------|
| **HTTP‑Only and SameSite cookies** | Prevents stolen session cookies from being sent with cross‑site requests, reducing the payoff of a successful XSS. |
| **X‑Content‑Type‑Options: nosniff** | Stops browsers from interpreting non‑HTML resources as HTML, curbing MIME‑type confusion attacks. |
| **Strict‑Transport‑Security (HSTS)** | Guarantees the connection is encrypted, preventing network tampering that could inject scripts. |

These measures do not replace server‑side validation, but they raise the cost for an attacker.

---

### 5. Summary of the administrators’ counter‑measure  

1. **Perform a rigorous server‑side check** that rejects any input containing HTML tags or characters that could start a tag.  
2. **Escape the stored value** on output (HTML‑encode) so that even malformed input is rendered harmless.  
3. **Deploy a Content‑Security‑Policy** that disallows inline scripts and limits script sources to the site’s own origin.  
4. Optionally apply ancillary headers (HTTP‑Only, SameSite, X‑Content‑Type‑Options, HSTS) for defense‑in‑depth.

By moving the policy enforcement from the mutable client side to the immutable server side and by adding a CSP, the administrators ensure that Eve cannot inject HTML into her *about‑me* page, even if she manipulates the browser or the network. This fully prevents the attack described in part C.1.
