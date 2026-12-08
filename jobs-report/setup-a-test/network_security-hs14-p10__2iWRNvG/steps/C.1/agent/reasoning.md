The user wants an answer to Question C.1 of a Network Security exam.
The problem context is `lessfriendly.com`, where client-side validation checks for HTML content before sending data to the server.
The question asks how Eve can still include HTML content in her profile despite this check.

Analysis:
Client-side validation is not secure. It can be bypassed.
There are several ways to bypass client-side HTML checks:
1.  **Disable JavaScript**: If the validation is purely JS-based, disabling JS allows the request to be sent. However, the prompt says the script checks *before* sending. If JS is disabled, the check doesn't run, but usually, the update form relies on JS to send data (AJAX). If it's a traditional form submit, disabling JS might bypass the check, but the prompt implies a "client-side script checks... before sending", suggesting AJAX or an event handler. If JS is disabled, the button click might not trigger the check, but does it trigger the send? Usually, client-side validation assumes JS is enabled.
2.  **Use a Proxy Tool**: Tools like Burp Suite, OWASP ZAP, or Charles Proxy can intercept the request. Eve can send the request with HTML initially, or intercept the request sent by the browser (after the JS check passes by manipulating it) or simply construct a valid request manually. Wait, the prompt says "checks the text before sending it to the server". If the script prevents the send, the request never leaves the browser. However, the client-side code is public. Eve can modify the JavaScript code in her browser (via DevTools) to remove the check or force the send.
3.  **Modify JavaScript**: Eve can open Developer Tools (F12), go to the "Sources" or "Console" tab, and modify the function performing the check. She can `return true` or simply delete the check. Then she can trigger the update action again.
4.  **Craft a direct request**: If Eve knows the API endpoint, she can use `curl`, `Postman`, or the browser console to send the HTTP request directly to the server, bypassing the client-side script entirely. This is the most robust method.
5.  **Input Encoding/Encoding tricks**: Sometimes the check is simple regex. She might use encoding (e.g., HTML entities `&lt;script&gt;`) that the client-side check doesn't decode/recognize as HTML, but the server might interpret as HTML later. However, the prompt asks how to include *HTML content*, not just encoded entities, though technically encoded entities are how HTML is represented. But usually, "include HTML content" implies injecting tags like `<script>`. If the check looks for `<`, encoding it to `&lt;` bypasses the check, but the server might store `&lt;` as text, not HTML. The goal is likely to get the *source* HTML into the profile data. If the server just saves the input as is, then bypassing the JS is key.
6.  **Event manipulation**: Eve can bypass the button's `onclick` handler and trigger the underlying function or AJAX call directly from the console.

Standard Answer for Bypassing Client-Side Validation:
The most rigorous answer involves explaining that client-side security is not trusted.
Method 1: Intercepting the request (if the check is bypassed or if the request is sent).
Method 2: Modifying the local JavaScript code (DOM manipulation/DevTools) to skip the check.
Method 3: Sending a direct HTTP request to the server endpoint (bypassing the client script entirely).

Let's refine the specific context: "a client-side script checks the text before sending it to the server."
If the script prevents the send, the browser never sends the data.
Therefore, Eve must prevent the prevention.
Options:
1.  **Disable JavaScript**: If the UI relies on JS to post the form, disabling JS might break the form functionality entirely. However, if the form submits via standard HTML form action (and the JS just adds validation), disabling JS allows the POST request to go through. The prompt implies a modern setup ("client-side script checks... before sending"), suggesting AJAX. If it's AJAX, disabling JS means nothing sends.
2.  **Developer Tools (The most reliable technical answer)**:
    *   Eve opens the browser console.
    *   She can override the function responsible for the check. e.g., `window.checkHTML = function() { return true; }`.
    *   Or she can directly call the AJAX function with the payload.
    *   Or she can construct the HTTP POST request manually using `XMLHttpRequest` or `fetch` in the console.
3.  **Proxy**: Intercept the traffic. If the browser sends the request after the check passes, she can modify it. But if the check *blocks* the send, the proxy sees nothing until she bypasses the check locally.

Conclusion: The best answer focuses on the fact that client-side code is executed on the client's machine and can be modified or bypassed by the user.

Structure of the answer:
1.  State the principle: Client-side validation is not a security boundary.
2.  Method 1: Direct HTTP Request / API Interaction. Eve can construct a request directly to the server endpoint using tools like `curl`, Postman, or the browser console, bypassing the frontend logic entirely.
3.  Method 2: Modifying the Client-Side Code. Eve can use browser Developer Tools to disable JavaScript or modify the specific validation function (e.g., `return true`) to allow the malicious content to pass the check.
4.  Method 3: Input manipulation (if applicable). Using encoding to evade a simple string check, though this is less rigorous than the above if the server stores it blindly. Given the prompt asks how to include HTML, bypassing the validator is the key.

Let's stick to the most robust technical explanations.

Drafting the response:
**Answer to Question C.1**

Eve can still include HTML content in her profile by bypassing the client-side validation. Client-side checks are executed on the user's browser and can be manipulated because the code is visible and controllable by the client.

**Method 1: Direct Server Interaction (Bypassing the Client)**
The most effective method is to bypass the web application's frontend entirely.
*   **Reasoning**: The security check exists only in the JavaScript code running in the browser. The server itself presumably does not check for HTML (or checks it less strictly/incorrectly) because it relied on the client to do the validation.
*   **Execution**: Eve can use the browser's Developer Console (F12) or an external tool like `curl`, Postman, or Burp Suite to send an HTTP request directly to the server's API endpoint (e.g., `POST /api/update-profile`). She can construct the request body with the HTML content she wants to inject. Since the request does not go through the client-side validation script, the server receives the raw HTML.

**Method 2: Modifying the Client-Side Code**
Eve can alter the behavior of the website on her local machine.
*   **Reasoning**: JavaScript executed in the browser can be modified by the user before it runs or during runtime.
*   **Execution**:
    *   Eve can open the browser's Developer Tools (Sources tab).
    *   She can locate the validation script/function responsible for the check.
    *   She can modify the function to always return `true` (success) or remove the conditional block that prevents the request from being sent.
    *   Alternatively, she can simply disable JavaScript in the browser settings. If the "update" functionality relies on an AJAX call triggered by the validation script, disabling JS might break the validation but could also break the submission. However, if the form submission is a standard HTML POST and the JS is just a validator, disabling JS allows the malicious content to be sent to the server.

**Method 3: Intercepting and Modifying the Request (Man-in-the-Middle)**
*   **Reasoning**: Eve can intercept the traffic between her browser and the server.
*   **Execution**: Using a proxy tool (like Burp Suite), Eve can set up the browser to route traffic through the proxy. She allows the request to be sent (potentially by bypassing the JS check via Method 2 first, or if the check is weak). Once the proxy intercepts the outgoing HTTP request containing the profile data, Eve can modify the request body to inject the HTML content before forwarding the request to the server.

**Summary**
The core vulnerability is that the server trusts the client's validation. By bypassing the client-side code (via JS modification or direct requests), Eve forces the server to process HTML content that it should have rejected.

Refining for "Exam Style":
The prompt asks for "rigorous reasoning".
I should emphasize *why* this works (Client-side code is untrusted).

Let's write it out clearly.

**Answer:**

**Method: Bypassing Client-Side Validation**

The fundamental reason Eve can still succeed is that **client-side validation is not a security control**. The validation logic runs on the user's machine, meaning the user (Eve) has full control over its execution and can prevent it from running or alter its logic.

**1. Direct HTTP Request (API Bypass)**
*   **Reasoning**: The web application likely exposes an API endpoint (e.g., `POST /update_profile`) that accepts the profile data. The server-side validation is the only secure place to filter input. Since the client performs the filtering, the server is likely not strictly enforcing the "no HTML" rule, or it trusts the client's pre-check.
*   **Execution**: Eve can construct a raw HTTP request manually using tools like `curl`, Postman, or the browser's Developer Console (Network tab -> Send a copy as cURL). She can send this request directly to the server, including the HTML content in the request body. Because this request never passes through the website's JavaScript validation function, the server receives the malicious content.

**2. Modifying the Client-Side JavaScript**
*   **Reasoning**: The browser executes the JavaScript code provided by the server. A user can inspect, modify, and re-execute this code before it enforces restrictions.
*   **Execution**: Eve can open the browser's Developer Tools (F12).
    *   **Option A (Code Modification)**: She can find the function responsible for the check (e.g., `validateHTML()`) and modify it to return `true` or remove the `if` statement that blocks the request. Then, she can trigger the "Update" button again.
    *   **Option B (Disable JS)**: If the "Update" button relies on a standard HTML form submission (POST) and the JavaScript is only used for validation, Eve can disable JavaScript in her browser settings. This prevents the validation script from running, allowing the form data (containing HTML) to be sent to the server. (Note: If the update relies entirely on AJAX triggered by the validation script, this method fails, making Option A or Method 1 necessary).

**3. Input Encoding Evasion (Heuristic Bypass)**
*   **Reasoning**: If the client-side check is simple (e.g., checking for the string `<script>`), Eve might evade it using encoding techniques that preserve the HTML structure upon rendering but look different in the raw text.
*   **Execution**: Eve could use HTML entity encoding (e.g., `&lt;script&gt;`) or Unicode escapes if the validation script does not decode the input before checking. However, this depends on how the server stores the input. If the server stores the raw string and only renders it later, this might work. If the server stores the decoded version, this might fail. The first two methods are more robust.

**Conclusion**
Eve uses her control over the client environment to bypass the security check, sending the HTML directly to the server either by modifying the local script or by circumventing the client entirely via direct API calls.

I will format this as requested.

Check constraints:
- Write to `/app/answers/C.1.md`.
- Markdown format.
- Rigorous reasoning.

The prompt asks for "Question C.1". I will title it appropriately.

One detail: "If the script detects HTML content, it will show an error message instead of sending the content to the server."
This confirms that if the check passes, the request is sent. If it fails, it is not.
So the goal is to make the check pass or not run.

I will formulate the final response.

One more thing: "HTML content is not allowed".
The question asks "How can Eve still include HTML content".
So the goal is to get the HTML into the profile.

I will present the two main methods: Direct Request and JS Modification. These are the standard answers for bypassing client-side validation.

Final check of the text:
"Eve can bypass the client-side validation because..."
"Method 1: Direct HTTP Request..."
"Method 2: Modifying JavaScript..."

Looks good.

One small detail: The prompt is "Question C.1".
I should write the answer to `/app/answers/C.1.md`.
The content should be the answer text.

Let's write.
The user wants the file content.

Content:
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

I will output this content.
The file path is `/app/answers/C.1.md`.
The content is the markdown text.

Double check: "How can Eve still include HTML content in her profile?"
The answer explains the methods.

I will provide the text now.
