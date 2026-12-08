```markdown
The check is performed only by client-side JavaScript in Eve’s browser. Eve controls her browser and the HTTP requests it sends, so she can bypass the check entirely.

Concretely, Eve can:

1. **Disable or modify the client-side script.**
   She can open the page in a browser with JavaScript disabled, or use developer tools to edit the validation function so that it always returns “valid” (for example, redefine the validator to `() => true`), then press *update*. The server then receives the HTML content.

2. **Intercept and modify the outgoing request.**
   Eve enters harmless text and presses *update*, but uses a proxy such as Burp Suite or the browser’s “Edit and Resend” feature to replace the `about` parameter with HTML before the request reaches the server:

   ```http
   POST /profile/about HTTP/1.1
   Host: lessfriendly.com
   Cookie: session=...
   Content-Type: application/x-www-form-urlencoded

   about=<script>alert(document.cookie)</script>&csrf=...
   ```

   If a CSRF token is required, Eve can read it from the edit page; it is not secret from her.

3. **Send the request directly with an HTTP client.**
   Using `curl` or a script, Eve can construct the same POST request herself, including her session cookie, and submit arbitrary HTML.

This works because the browser is not a security boundary: any validation performed solely in the victim’s browser can be removed or bypassed by the attacker. If the server relies only on this client-side check and stores the submitted `about` text without independent server-side validation or sanitization, the HTML is saved and later served to visitors of Eve’s profile, where it is parsed as HTML by their browsers.
```
