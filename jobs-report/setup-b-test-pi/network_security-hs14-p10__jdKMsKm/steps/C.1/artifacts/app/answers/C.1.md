# Question C.1: Bypassing Client-Side HTML Blocking

## Answer

Eve can still include HTML content in her profile because **client-side validation can be bypassed entirely**. Client-side checks are executed in the victim's (or in this case, the attacker's) browser, meaning Eve has full control over the execution environment and can circumvent the validation with multiple techniques.

## Why Client-Side Validation Is Inherently Insecure

Client-side validation was designed to provide a better user experience (e.g., immediate feedback without a round-trip to the server), **not security**. From a security perspective:

1. **The client is untrusted.** Any code running in the user's browser can be viewed, modified, disabled, or completely bypassed by that user.
2. **The server is the authority.** Only server-side validation can enforce rules, because the server is the only party that controls the data storage logic.

Since lessfriendly.com relies **exclusively** on a client-side script to block HTML content, Eve can bypass this check using any of the methods described below.

---

## Bypass Methods

### Method 1: Disable JavaScript in the Browser

The simplest and most universal method. If Eve disables JavaScript in her browser settings, the validation script never executes. When she presses the *Update* button, the form is submitted directly to the server via a standard HTTP POST request, and the HTML content reaches the server unfiltered.

**Steps:**
1. Open browser settings and disable JavaScript (or use a browser extension like NoScript).
2. Navigate to the profile edit page.
3. Enter HTML content in the *about me* field (the client-side validation error will never appear because the script never runs).
4. Press *Update*.
5. The browser sends a raw HTTP POST request to the server containing the HTML content in the form data.

**Why this works:** The client-side JavaScript that performs the HTML check does not execute at all, so no error message is shown and the form is submitted normally. The server, lacking any server-side validation, accepts the content as-is.

---

### Method 2: Intercept and Modify the HTTP Request with a Proxy Tool

Eve can use an HTTP proxy tool such as **Burp Suite**, **OWASP ZAP**, **mitmproxy**, or even the browser's built-in **Developer Tools** network inspector to intercept, inspect, and modify the HTTP request before it reaches the server.

**Using Burp Suite (or similar proxy):**
1. Configure the browser to route traffic through the proxy (e.g., `127.0.0.1:8080`).
2. Compose the profile edit request normally. When the request is about to be sent, the proxy intercepts it.
3. Manually edit the request body to include the HTML content in the relevant field.
4. Forward the modified request to the server.

**Using Browser Developer Tools:**
1. Open Developer Tools (F12) and go to the **Network** tab.
2. Edit the profile and attempt to submit.
3. Before the form submission completes (or using a tool like LiveHTTPHeaders or Postman), construct a raw HTTP POST request manually.

```http
POST /profile/update HTTP/1.1
Host: lessfriendly.com
Content-Type: application/x-www-form-urlencoded

about_me=<script>alert('XSS')</script>&user_id=12345
```

**Why this works:** The proxy sits between the browser and the server, allowing Eve to modify any part of the HTTP request. The client-side validation runs in the browser and may still show an error, but Eve simply ignores it and forwards the crafted request through the proxy directly to the server.

---

### Method 3: Modify or Disable the Client-Side JavaScript

Eve can directly edit the JavaScript code running in her browser to remove or bypass the validation check.

**Using Developer Tools (Console):**
Eve can override the validation function in the browser console:

```javascript
// Override the validation function to always return true (or do nothing)
window.validateHTML = function() { return true; };

// Or remove the event listener that triggers the validation
document.getElementById('updateBtn').removeEventListener('click', validationHandler);

// Or simply prevent the validation from blocking form submission
document.querySelector('form').addEventListener('submit', function(e) {
  e.preventDefault();
  // Submit manually without validation
  fetch('/profile/update', {
    method: 'POST',
    headers: {'Content-Type': 'application/x-www-form-urlencoded'},
    body: new URLSearchParams({about_me: "<script>alert('XSS')</script>"})
  });
});
```

**Monkey Patching the DOM:**
Eve can also modify the DOM or the form's event handlers directly through the Elements or Console tabs in Developer Tools:

```javascript
// Remove the onsubmit handler from the form
document.getElementById('profileForm').onsubmit = null;

// Or override the function that checks for HTML content
const originalCheck = window.detectHTMLContent;
window.detectHTMLContent = function(text) { return false; }; // Pretend there's no HTML
```

**Why this works:** JavaScript code runs in the browser and can be freely modified by anyone with access to the browser. The server receives the form data regardless of what modifications Eve makes to the client-side code.

---

### Method 4: Send a Direct HTTP Request (No Browser Needed)

Eve can bypass the browser entirely and send an HTTP POST request directly to the server using tools like `curl`, Python's `requests` library, or Postman.

**Using curl:**
```bash
curl -X POST https://lessfriendly.com/profile/update \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Cookie: session_id=EVE's_session_cookie" \
  -d "about_me=<img src=x onerror=alert(document.cookie)>&submit=Update"
```

**Using Python:**
```python
import requests

cookies = {'session_id': "EVE's_session_cookie"}
data = {
    'about_me': '<img src=x onerror=alert(document.cookie)>',
    'submit': 'Update'
}
response = requests.post('https://lessfriendly.com/profile/update',
                         data=data, cookies=cookies)
```

**Why this works:** This method entirely sidesteps the browser and its client-side JavaScript. Eve crafts the HTTP request directly, including her HTML payload in the POST body, and sends it to the server.

---

### Method 5: Exploit Alternative Input Vectors

If the HTML content validation is applied only to the *about me* text field's primary submission path, Eve might find alternative ways to inject HTML through:

1. **Hidden form fields** — the client-side validation may only check the visible `about_me` field but not additional hidden fields.
2. **AJAX request manipulation** — if the form uses AJAX (JavaScript `fetch` or `XMLHttpRequest`), Eve can directly craft the AJAX request in the console, bypassing the validation.
3. **Different HTTP methods** — if the server also accepts requests via `PUT` or other methods, Eve can use a different endpoint that lacks the same client-side guard.

---

## Why the Server Should Also Validate

This entire attack demonstrates a fundamental principle of web application security:

> **Never trust client-side input validation. Always perform validation on the server side.**

The server is the only party that controls the data storage layer. Client-side validation can be disabled, bypassed, or modified by anyone interacting with the application. To properly prevent HTML content injection, lessfriendly.com must implement **server-side input validation** and **output encoding**:

1. **Server-side sanitization** — strip or encode all HTML tags and dangerous attributes when the data is received on the server, regardless of whether the client flagged it.
2. **Output encoding** — when rendering the *about me* content on any page, escape HTML entities (`<` → `&lt;`, `>` → `&gt;`, etc.) so that even if malicious content is stored, it is rendered as plain text rather than executed.

## Summary

| Method | Difficulty | Technical Skill Required |
|--------|-----------|------------------------|
| Disable JavaScript | Trivial | None |
| Proxy/Intercept | Easy | Low |
| Modify JavaScript | Easy | Low |
| Direct HTTP Request | Easy | Low to Medium |
| Alternative Vectors | Easy | Low |

All methods require only basic knowledge of web browsers and HTTP. No advanced exploitation skills are needed, which is precisely why client-side validation alone is never sufficient for security enforcement.
