

# Answer to Question C.2

To prevent the bypass of client-side validation, the administrators must implement **server-side validation** as the primary defense, reinforced by **output encoding** for defense in depth.

### Rigorous Reasoning

1. **Inherent Insecurity of Client-Side Validation**: 
   Client-side scripts run in the user's browser and are entirely under the attacker's control. Eve can trivially bypass these checks by:
   * Disabling JavaScript in her browser.
   * Using browser Developer Tools to inspect and delete or modify the validation script.
   * Using HTTP proxy tools (e.g., Burp Suite) or command-line tools (e.g., `curl`, Python `requests`) to intercept the HTTP request, strip or modify the payload to include raw HTML, and forward it directly to the server, completely ignoring the client-side script.
   Since the server currently processes the request without verifying its integrity or content, it blindly trusts the client's pre-checks.

2. **Mandatory Server-Side Validation**:
   The administrators must move the input validation logic from the client to the server. When the server receives the `update` request, it must independently parse the submitted `about me` text. The server should:
   * Scan the input against a strict policy (either a strict allow-list of permitted plain-text characters or a comprehensive deny-list of HTML tags, attributes, and event handlers).
   * If any HTML or prohibited content is detected, the server must reject the request (e.g., returning a `400 Bad Request` or `403 Forbidden` status) and return an error message to the client.
   * Only store the input in the database if it passes the server-side validation. 
   Because the server is under the administrators' control and processes requests directly, an attacker cannot bypass this check regardless of client-side modifications or disabled JavaScript.

3. **Defense in Depth via Output Encoding**:
   In addition to server-side validation, administrators should implement strict **output encoding** (context-sensitive escaping) when rendering the `about me` section on a viewer's profile. By automatically converting special characters like `<`, `>`, `&`, and `"` into their corresponding HTML entities (e.g., `&lt;`, `&gt;`, `&amp;`, `&quot;`), the browser will interpret any remaining or erroneously slipped malicious input as literal text rather than executable HTML/JavaScript. This ensures that even if a validation edge case is missed, Cross-Site Scripting (XSS) cannot execute.

By enforcing strict server-side validation and applying output encoding during rendering, lessfriendly.com will reliably prevent HTML injection regardless of how the client submits the data.