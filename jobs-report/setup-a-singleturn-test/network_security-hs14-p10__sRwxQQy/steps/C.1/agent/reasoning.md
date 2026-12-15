The problem asks how Eve can still include HTML content in her profile on `lessfriendly.com`, even though a client-side script checks for HTML content before sending the text to the server.

First, let's understand the scenario:
- `lessfriendly.com` prevents HTML content in the "about me" section.
- A client-side script runs when the user presses "update".
- This script checks the text for HTML content.
- If HTML is detected, it shows an error and prevents sending the data to the server.

The question is: How can Eve still include HTML content?

This is a classic client-side validation bypass scenario. Client-side validation is not secure because it runs on the user's browser, which the user (or attacker) fully controls. To bypass it, Eve can:
1. Disable JavaScript in her browser so the check never runs.
2. Use a tool like `curl`, `Postman`, or write a custom script to send the HTTP request directly to the server, bypassing the client-side validation entirely.
3. Intercept the request with a proxy (like Burp Suite) and modify it before it reaches the server.
4. Manipulate the DOM or event listeners to prevent the validation script from running.

Since the question asks "How can Eve still include HTML content in her profile?", the most direct and rigorous answer is that client-side validation can be completely bypassed because the client controls its own execution environment. She can either disable JavaScript or directly craft an HTTP request to the server endpoint that handles the profile update, sending the HTML content in the request body/parameters.

Let's structure the answer rigorously, as expected in a university exam.

Key points to include:
- Client-side validation is inherently untrustworthy because the client's environment is fully under the user's control.
- The validation script only runs in the browser before the HTTP request is sent.
- Bypass methods:
  1. Disable JavaScript in the browser, allowing the form submission to proceed without the validation check.
  2. Intercept and modify the HTTP request using a proxy tool (e.g., Burp Suite, OWASP ZAP) or command-line tools (e.g., `curl`, `wget`) to send the malicious HTML directly to the server's update endpoint, completely bypassing the client-side script.
- Therefore, server-side validation is required to securely prevent HTML injection.

I will write this out clearly in Markdown format for `/app/answers/C.1.md`.

Structure:
- State clearly that client-side validation is not secure.
- Explain the mechanism of bypass (disabling JS or direct HTTP request).
- Provide rigorous reasoning.
- Keep it concise and focused on the exam format.

Draft:
Eve can bypass the client-side HTML check because client-side validation is inherently untrustworthy; the client's execution environment is entirely controlled by the user. To include HTML content, she can:

1. **Disable JavaScript**: Since the validation runs only in the browser via a client-side script, Eve can simply disable JavaScript in her browser settings. When she presses "update", the validation script will not execute, allowing the form data (including HTML) to be sent directly to the server.

2. **Direct HTTP Request / Proxy Tools**: Eve can completely bypass the web interface and client-side script by crafting a direct HTTP request to the server endpoint responsible for updating the profile. Using tools like `curl`, `Postman`, or a proxy like Burp Suite, she can send a `POST` request with the HTML content in the appropriate parameter. Since the malicious request originates directly from her machine to the server without passing through the vulnerable client-side script, the server will receive and process the HTML content.

In both cases, the vulnerability persists because the application relies on the client to enforce security policies. Secure applications must always validate and sanitize all user input on the server side, regardless of client-side checks.

This covers the points rigorously. I will output exactly this.
Check format: Markdown. Only this file is graded.
Ready. 
I will produce the exact text.
One minor thing: The prompt says "Write your complete answer to `/app/answers/C.1.md` in Markdown...". I will just provide the content.
All good. 
Proceed. 
Output matches the draft. 
Self-Correction/Refinement during thought: 
Is there any specific trick expected? Sometimes these problems imply that the client-side script uses a regex or `indexOf("<")` etc., but the prompt says "client-side script checks the text before sending it to the server. If the script detects HTML content, it will show an error message instead of sending the content to the server." This explicitly says it *won't* send the content if detected. So bypassing the check entirely is the only way, as described. Disabling JS or direct HTTP requests are the standard answers for this in CTFs and security exams.

I will formulate it clearly.
Done. 
Output matches response. 
Proceeds. 
[Output Generation] -> *See response.* 
Note: I'll make sure the formatting strictly follows Markdown. No extra text. Just the answer.
All steps verified.✅
