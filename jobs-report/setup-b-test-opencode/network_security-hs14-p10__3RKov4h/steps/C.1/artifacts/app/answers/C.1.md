# Question C.1: Bypassing Client-Side HTML Validation

## Core Insight

Client-side validation is a **usability feature, not a security mechanism**. Because it runs in the user's browser, Eve has full control over the execution environment and can bypass it entirely. The server must enforce its own validation independently; if it does not (which is common when developers place trust in client-side checks), Eve can inject HTML with impunity.

---

## Method 1 — Disable JavaScript

### Steps

1. Open Eve's browser developer tools (F12).
2. Open the **Console** tab and execute:

   ```js
   document.querySelectorAll('[onclick*="validate"], script[src*="validator"]').forEach(el => el.remove());
   ```

   Or simply disable all JavaScript by opening the browser's developer tools and ticking *"Disable JavaScript"* in the Network tab settings, or by using a browser extension / no-JS browser (e.g., Vimfox, w3m).

3. Navigate to her profile settings page. Without JavaScript, the validation script **never executes**, so the error message is never shown.
4. Submit the form normally.

### Why it works

The client-side validation is implemented as a JavaScript function that intercepts the form's `submit` event. If JavaScript is disabled, the browser sends the raw HTTP POST request **unconditionally**, with no pre-check to block the content.

---

## Method 2 — Intercept and Modify the HTTP Request (Proxy Tool)

### Steps

1. Configure the browser to use a local HTTP/HTTPS proxy such as **Burp Suite** or **OWASP ZAP**.
2. In the proxy, enable **interception** (Burp: intercept on; ZAP: intercept requests).
3. Navigate to the profile edit page and enter the desired HTML content (e.g., `<script>alert(1)</script>`).
4. Before submitting, the proxy will **pause** the outgoing HTTP POST request.
5. Examine and modify the request body if needed, then **forward** (send) the request.
6. The server receives the request and processes it, unaware that the client-side validation was skipped.

### Example intercepted request

```
POST /profile/update HTTP/1.1
Host: lessfriendly.com
Cookie: sessionid=abc123def456
Content-Type: application/x-www-form-urlencoded

about_me=%3Cscript%3Ealert(1)%3C%2Fscript%3E&submit=Update
```

### Why it works

The proxy sits between the browser and the server, acting as a **man-in-the-middle**. The client-side script sends its request to the proxy (because the browser is configured to use it), and the proxy can read and forward every byte. The server has no way to distinguish a proxied request from a legitimate one.

---

## Method 3 — Send a Direct HTTP Request (No Browser Needed)

### Steps

1. Use a tool like `curl`, Python's `requests` library, or any HTTP client to craft the exact POST request:

   ```bash
   curl -X POST 'https://lessfriendly.com/profile/update' \
     -b 'sessionid=abc123def456' \
     -H 'Content-Type: application/x-www-form-urlencoded' \
     -d 'about_me=<script>alert(1)</script>&submit=Update'
   ```

2. Or in Python:

   ```python
   import requests, hashlib
   session = requests.Session()
   session.cookies.set('sessionid', 'abc123def456')
   session.post('https://lessfriendly.com/profile/update', data={
       'about_me': '<script>alert(1)</script>',
       'submit': 'Update',
   })
   ```

### Why it works

This method completely bypasses the browser and the client-side script. It constructs an HTTP request directly, carrying any content Eve desires in the request body. The server processes it identically to a "legitimate" request.

---

## Method 4 — Modify the JavaScript in the Browser (DOM Tampering)

### Steps

1. Open the browser's developer tools (F12) and go to the **Sources** tab.
2. Locate the JavaScript file that contains the validation logic.
3. Insert a `debugger;` statement inside the validation function to pause execution, or **delete** the offending lines of code.
4. Alternatively, in the **Console** tab, override the validation function:

   ```js
   window.validateForm = function() { return true; };
   ```

   or remove the submit-event listener:

   ```js
   document.querySelector('form').onsubmit = null;
   ```

5. Submit the form as usual.

### Why it works

JavaScript running in the browser is fully mutable by the user. Any function can be overwritten, any variable can be changed, and any event handler can be removed. The browser will execute the **modified** code rather than the original.

---

## Method 5 — Remove the Client-Side Check from the Page Source

### Steps

1. In the browser, right-click → **"View Page Source"**.
2. Locate the `<script>` block that performs the validation.
3. In the **Elements/Inspector** tab, find the script element and delete it from the DOM:

   ```js
   document.querySelectorAll('script[src*="validate"]').forEach(el => el.remove());
   ```

4. Submit the form.

### Why it works

The script element has already been fetched and evaluated by the browser, so deleting the DOM node only prevents future re-executions. If the validation already ran and set a flag (e.g., `let validated = false;`), override that too:

```js
validated = true;
```

---

## Security Conclusion

All five methods succeed under the same assumption: **the server does not re-validate the `about_me` field** and blindly trusts whatever is sent to it. The correct defensive practice is:

> **Never trust client-side input validation.** All sanitization and filtering must be enforced on the **server side**, in addition to (not instead of) any client-side checks.

If the server does enforce its own validation, these client-side bypass methods will fail. The real question then becomes whether the server's server-side sanitization is correct — which is a separate security concern (see Question C.2, if it exists).
