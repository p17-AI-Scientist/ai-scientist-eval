

### Answer to Question C.1

**Analysis**
The security check described is a **client-side validation**. In web security, client-side validation is never considered a sufficient security boundary. Because the validation logic runs in the user's browser, the user (Eve) has full control over the execution environment and can manipulate the code or bypass the browser entirely.

**Methods to Bypass the Check**

1.  **Direct Server Interaction (Bypassing the Client)**
    *   **Reasoning**: The web application relies on the client to filter malicious input before sending it to the server. This implies that the server-side logic may not strictly enforce the "no HTML" rule, or it trusts the client's pre-check. Eve can exploit this by removing the client from the loop.
    *   **Execution**: Eve can use the browser's Developer Console or an external tool (like `curl`, Postman, or Burp Suite) to construct a direct HTTP request to the server's API endpoint (e.g., `POST /update-profile`). She can send the request with the HTML content included in the payload. Since this request is constructed manually and does not pass through the website's JavaScript validation script, the server receives the raw HTML.

2.  **Modifying the Client-Side JavaScript**
    *   **Reasoning**: JavaScript executed by the browser is public source code. Eve can inspect and modify this code to alter its behavior before it executes or during runtime.
    *   **Execution**:
        *   **Code Modification**: Eve can open the browser's Developer Tools (F12), navigate to the "Sources" tab, and locate the validation function. She can modify the function to always return `true` (success) or remove the conditional logic that prevents the request from being sent. Once modified, she can trigger the "Update" button, and the browser will send the malicious content.
        *   **Disabling JavaScript**: If the "Update" action is triggered by a standard HTML form submission (POST) and the JavaScript is solely for validation, Eve can disable JavaScript in her browser settings. This prevents the validation script from running, allowing the form data (containing HTML) to be submitted to the server. (Note: If the update relies exclusively on AJAX triggered by the validation script, simply disabling JS will prevent the update entirely, making the code modification or direct request methods necessary).

**Conclusion**
Eve succeeds because the server trusts the client's validation. By bypassing the client-side script through direct API calls or code modification, she forces the server to accept and store the HTML content.