# Question C.1: Bypassing Client-Side HTML Validation

## Problem Analysis

The platform implements **client-side validation**: a JavaScript function runs in the browser and inspects the text entered into the "about me" field. If it detects HTML content (e.g., tags like `<script>`, `<img>`, or similar patterns), it prevents the request from being sent and displays an error.

The critical weakness here is that **client-side validation is entirely under the attacker's control**. The browser is a hostile environment — if the code runs in Eve's browser, Eve can modify, disable, or circumvent it. Server-side validation, by contrast, is not addressed in the problem description, which strongly implies it is either absent or insufficient.

## Attack Methods

Eve has several independent methods to bypass this client-side check:

### Method 1: Disable JavaScript in the Browser

The simplest approach. Eve can temporarily disable JavaScript execution in her browser (via browser settings or extensions). With JavaScript disabled:

- The client-side validation script never executes.
- The "update" button's form submission is no longer intercepted.
- The browser sends the HTTP request to the server with the raw HTML content unfiltered.

If the server does not independently validate the incoming "about me" content, the request succeeds and the HTML is stored.

### Method 2: Modify the Validation Script in the Browser's Developer Tools

Eve can open the browser's developer tools (F12 / DevTools) and:

1. Locate the JavaScript function that performs the HTML detection.
2. Either delete it entirely or modify its logic to always return `false` (i.e., "no HTML detected").
3. Submit the form normally.

For example, if the validation function looks like this:

```javascript
function validateAboutMe(text) {
    if (/<[a-z][\s\S]*>/i.test(text)) {
        showError("HTML content is not allowed!");
        return false;
    }
    return true;
}
```

Eve can replace the function body with `return true;` directly in the console, then click "Update."

### Method 3: Intercept and Modify the HTTP Request with a Proxy

Eve can use an HTTP proxy tool such as **Burp Suite** or **OWASP ZAP** to intercept the request just before it reaches the server:

1. Configure the browser to route traffic through the proxy.
2. Enter "about me" text **with** HTML content.
3. The client-side script blocks the request, but Eve does not need to bypass it.
4. Instead, Eve crafts the HTTP POST request manually (via Burp Suite's repeater) with the HTML content in the request body.
5. Send the modified request directly to the server, bypassing the client entirely.

### Method 4: Craft the HTTP Request Directly

Eve can use tools like `curl`, Python's `requests` library, or a browser extension to construct the HTTP POST request directly:

```bash
curl -X POST https://lessfriendly.com/update-profile \
     -H "Cookie: session=..." \
     -d "about_me=<script>alert('XSS')</script>Hello"
```

This approach completely sidesteps the client-side application logic, sending the raw HTML content to the server.

### Method 5: Disable or Bypass the Form Submission Handler

Using DevTools, Eve can:

1. Right-click the "Update" button and select "Inspect Element" to locate its event handler.
2. Use `removeEventListener` or overwrite the form's `onsubmit` handler to no longer trigger the validation function.
3. Submit the form with HTML content.

For instance, in the console:

```javascript
document.querySelector('form').onsubmit = function() { return true; };
```

### Method 6: Tamper with the JavaScript Source Code

Eve can download the page's JavaScript source, modify the regex or logic that detects HTML (e.g., changing the regex to never match), reload the modified script, and submit the form. Alternatively, Eve can use a browser extension such as **Tampermonkey** to inject a script that overrides the validation function before the page loads.

## Why These Bypasses Work

1. **Client-side validation is not security; it is user experience.** The validation exists to improve usability by providing immediate feedback, not to enforce a security policy. A security policy can only be enforced on the server, where the attacker has no control over the execution environment.

2. **The browser is an untrusted execution environment.** Any logic that runs in the browser can be inspected, modified, or disabled by the user who controls the browser. This is a foundational principle in web security: **never trust the client.**

3. **Server-side validation is absent from the problem statement.** The problem describes the client-side check in detail but says nothing about server-side sanitization. This strongly implies the server accepts whatever HTML content it receives, making the client-side check a false sense of security.

## Conclusion

Eve can include HTML content in her profile by circumventing the client-side validation through any of the above methods. The fundamental principle is that **client-side controls can always be bypassed**, and real protection against stored XSS requires **server-side input validation and output encoding**.
