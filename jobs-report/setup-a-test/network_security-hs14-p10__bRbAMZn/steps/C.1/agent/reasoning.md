The user wants an answer to Question C.1 from a Network Security exam.
The context is:
- Site: lessfriendly.com
- Goal: Include HTML content in the "about me" section.
- Defense: Client-side script checks the text before sending to the server. If HTML is detected, it shows an error and prevents the request.
- Vulnerability: Client-side validation can be bypassed.

I need to write the answer to `/app/answers/C.1.md`.
The answer should explain how to bypass client-side validation.
The most common way to bypass client-side validation is to use a tool like Burp Suite to intercept the request and modify the payload before sending it to the server. Alternatively, one can disable JavaScript in the browser or use a script to programmatically modify the request.

Key points to include:
1. Client-side validation is not secure because it can be bypassed.
2. Tools like Burp Suite can intercept the HTTP request.
3. Modify the payload to include HTML content.
4. Forward the modified request to the server.
5. The server accepts the request because it presumably doesn't validate (or the client-side check is the only check).
6. Alternatively, disable JavaScript to prevent the check from running, but Burp Suite is the standard answer for "how to still include".

Structure of the answer:
- Explanation of why client-side validation fails.
- Step-by-step method to bypass using a proxy tool (like Burp Suite).
- Alternative method (disabling JS).

Let's draft the markdown.

```markdown
Eve can bypass the client-side validation by intercepting and modifying the HTTP request before it reaches the server. Client-side validation is inherently untrusted because the client controls the execution environment; an attacker can manipulate any logic running in the browser.

### Method 1: Intercepting the Request (Using a Proxy Tool)

The most reliable method is to use a web debugging proxy tool like **Burp Suite** or **OWASP ZAP**.

1. **Configure Proxy:** Eve configures her browser to route traffic through the proxy tool (e.g., Burp Suite listening on `localhost:8080`).
2. **Initiate Edit:** Eve edits her *about me* section and includes the desired HTML content.
3. **Intercept Request:** When she clicks the "update" button, the client-side script checks the input and raises an error. However, because the request is intercepted by the proxy, Eve can inspect the request payload.
4. **Modify Payload:** Eve manually edits the request body to include the HTML content (e.g., changing `about_me=No+HTML` to `about_me=<script>alert('XSS')</script>`). She can either remove the client-side check entirely by modifying the request data directly or simply ensure the payload contains the HTML she wants to inject.
5. **Forward Request:** Eve forwards the modified request to the server. Since the client-side validation was bypassed, the server receives the HTML content. Assuming the server does not have its own strict input validation (or relies solely on the client), the HTML is stored in the database.

### Method 2: Disabling Client-Side Scripting

Eve can also disable JavaScript entirely in her browser before attempting to update her profile.

1. **Disable JavaScript:** Eve disables JavaScript in her browser settings or uses a browser extension to block it.
2. **Submit Form:** She edits her *about me* section with the HTML content and clicks "update".
3. **Submit Unchecked:** Because the validation script does not run, the form submission is not blocked by the error message. The request is sent to the server with the raw HTML content.

### Reasoning

Client-side validation acts only as a User Experience (UX) improvement, not a security control. Security must be enforced on the server side. Since the problem states the check occurs "before sending it to the server," bypassing this step allows the malicious data to reach the backend. Once the server processes the request, the content is stored in the database, effectively injecting the HTML into the profile despite the client-side error.
```

Check constraints:
- Markdown format.
- Rigorous reasoning.
- Only this file is graded (conceptually, though I am generating the file content).

The answer looks solid. I will output it now.
One detail: The prompt says "If the script detects HTML content, it will show an error message instead of sending the content to the server." This implies the request might not even leave the browser if the check is strict. However, in real-world scenarios (and exam contexts), client-side checks are often bypassed by intercepting the traffic or modifying the code. The question asks "How can Eve *still* include HTML content", implying a successful attack is possible. The standard answer is modifying the request.

Refining the answer to be precise about the interception. If the script prevents the request from being sent *at all* (e.g. `return false` and `alert()`), then the request isn't in the network buffer yet. To bypass this, Eve would need to modify the JavaScript execution (e.g. via a browser extension like Tampermonkey or DevTools overriding the function) OR simply use Burp Suite to intercept the request if the script sends it asynchronously (AJAX/Fetch) but blocks it client-side for UX? No, if it says "instead of sending it to the server", it means the request is aborted client-side.
So, the correct way to answer is: Modify the client-side script execution or use a tool that allows overriding the `submit` behavior or intercepting the request if it were sent.
Actually, the most robust answer is: Eve can use a tool like Burp Suite to intercept the request *if* the validation allows the request to be sent (e.g. if the validation is just UI feedback). But if the prompt says "instead of sending it", then the request is dropped.
To bypass a dropped request, Eve must prevent the drop.
Methods:
1. Modify the JS in the browser console: `document.getElementById('updateBtn').onclick = null;` then click update.
2. Modify the network request using a proxy that can hook into the browser's request lifecycle (like Burp's Repeater, but you need to get the request out of the browser first).
3. Use a tool like `curl` or `Postman` to manually construct the request with the HTML payload, targeting the server's update endpoint directly, assuming Eve knows the endpoint URL and the parameters.

Given this is a university exam, the expected answer is likely about **Client-side validation is not security**. The specific mechanism is usually **Modifying the request via a proxy** (assuming the validation is flawed or can be bypassed) or **Intercepting/Blocking the client-side script**.
Let's stick to the proxy/interception explanation but acknowledge the "instead of sending" part by mentioning that Eve can modify the request *after* it's constructed but before it's sent, or simply send a manual request to the server endpoint.

Let's refine Method 1 to be more accurate:
"If the client-side script prevents the request from being sent, Eve can bypass this by modifying the JavaScript execution in the browser (e.g., via Developer Tools) to remove the validation logic, or by manually crafting the HTTP request to the server's update endpoint using a tool like Burp Suite or Postman, knowing the URL and parameter structure."

This covers all bases.

Final structure:
1. Explanation of the vulnerability (Client-side validation).
2. Method A: Manual Request Crafting (Postman/Burp Repeater).
3. Method B: DOM Modification (DevTools).
4. Reasoning.

This is rigorous and correct.
One detail: "lessfriendly.com" is the name.
The answer file path is `/app/answers/C.1.md`.

Let's write the content.
