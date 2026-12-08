# Answer C.1: Bypassing Client-Side HTML Validation

Eve can still include HTML because the check is performed only in the browser before the request is sent. Client-side validation is under Eve’s control and cannot enforce a server-side policy. The server must assume every request is attacker-controlled.

Concretely, Eve can:

1. **Intercept and modify the update request.**  
   She enters harmless text, presses *update*, and uses an intercepting proxy such as Burp Suite or OWASP ZAP to capture the outgoing request. She then replaces the *about me* field with HTML, e.g. `<img src=x onerror=alert(1)>`, and forwards the modified request to the server. The client-side check already ran on the harmless text, so it does not prevent the modified payload from reaching the server.

2. **Send the request directly.**  
   Eve can use `curl`, a browser console `fetch`, or another HTTP client to send a POST request directly to the update endpoint, including her session cookie and any CSRF token. Since the server has no server-side HTML validation, it accepts and stores the HTML.

3. **Disable or alter the client-side script.**  
   Eve can disable JavaScript, remove the validation event handler in the browser’s developer tools, edit the client-side script, or change the form submission logic so that the check is skipped. The modified browser then submits HTML to the server.

The crucial point is that the validation boundary is in the wrong place: Eve controls the client, so any check that runs only there can be bypassed. Unless the server independently validates, sanitizes, or rejects HTML before storing or rendering it, Eve can submit HTML content directly to the server and have it stored in her profile.
