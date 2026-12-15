The problem asks for a solution to Question C.2 of a network security exam.
The context:
lessfriendly.com prevents HTML content in the *about me* section using a client-side script.
Question C.1 asked how Eve can still include HTML content (bypassing client-side checks).
Question C.2 asks how the administrators of lessfriendly.com can prevent that.

To prevent client-side bypasses of input validation, the standard security practice is to implement server-side validation.
The client-side script can be easily bypassed by disabling JavaScript, modifying the script, sending HTTP requests directly (e.g., using curl or a custom script), or intercepting the request with a proxy (like Burp Suite) and modifying the payload before it reaches the server.

Therefore, the administrators must perform the validation on the server side.
They should parse the input, check for HTML tags/attributes/scripts, and reject or sanitize any input that contains HTML before storing it in the database or rendering it.
Additionally, they should use output encoding (or HTML entity encoding) when displaying user-generated content to mitigate XSS if any malicious content slips through or for other reasons. But the primary prevention for this specific bypass is server-side validation.

Let's structure the answer rigorously:
1. Identify the weakness: Client-side validation is not secure because it can be bypassed by attackers (e.g., disabling JS, intercepting/modifying HTTP requests, using scripts/curl).
2. State the solution: Implement server-side validation.
3. Explain how it works: The server must receive the raw input, parse it, and check for HTML content/tags/attributes. If HTML is detected, the server should reject the request and return an error message, regardless of what the client-side script says or did.
4. Mention defense in depth (optional but good): Even with server-side validation, output encoding (escaping special characters like `<`, `>`, `&`, etc., into HTML entities) should be used when rendering the *about me* content in HTML to prevent XSS from any other potential bypasses or malformed inputs.

Drafting the response:
To prevent bypasses of client-side validation, the administrators must implement **server-side validation**. 

Reasoning:
1. **Client-side validation is inherently insecure**: It can be easily bypassed by attackers who disable JavaScript in their browser, modify or remove the client-side validation script, or use tools like `curl`, Python scripts, or proxy tools (e.g., Burp Suite) to intercept and modify the HTTP POST/PUT requests sent to the server. Since the server currently trusts the client-side checks (or doesn't validate the input upon reception), an attacker can send malicious HTML directly to the server endpoint.

2. **Server-side validation as the solution**: The administrators must configure the server to independently validate the `about me` input upon receiving the update request. This involves:
   - Parsing the submitted text to detect HTML tags, attributes, or event handlers.
   - Checking the input against a strict allow-list of permitted characters or a deny-list of prohibited HTML constructs.
   - Rejecting the request with an appropriate HTTP error status (e.g., 400 Bad Request) and returning an error message to the client if HTML is detected, rather than storing the content in the database.

3. **Defense in Depth (Output Encoding)**: Additionally, the administrators should implement strict output encoding (HTML entity encoding) when rendering the `about me` section. Even if server-side validation misses a malicious payload due to an edge case, encoding characters like `<`, `>`, `&`, and quotes into their HTML entity equivalents (e.g., `&lt;`, `&gt;`) ensures that the browser interprets them as plain text rather than executable HTML/JavaScript, effectively neutralizing any XSS attempts.

Combining server-side validation with output encoding will effectively prevent Eve from injecting HTML into her profile.

This matches the 1-point requirement: it's concise, rigorous, and directly answers the question.
Let's format it properly as Markdown.
Check constraints: "Write your complete answer to `/app/answers/C.2.md` in Markdown... Give rigorous reasoning for each claim... Only this file is graded."
I will output just the markdown content.

Structure:
# Answer to Question C.2

To prevent the bypass of client-side validation, the administrators must implement **server-side validation** combined with **output encoding**. 

### Reasoning
1. **Vulnerability of Client-Side Validation**: Client-side checks can be trivially bypassed by attackers. Eve can disable JavaScript, modify the validation script in the browser's Developer Tools, or use HTTP client tools (e.g., `curl`, Postman, or Burp Suite) to intercept the HTTP request and inject HTML directly, skipping the client-side script entirely. Since the server currently does not independently verify the input, it accepts the malicious payload.
2. **Server-Side Validation**: The primary defense is to move the validation logic to the server. Upon receiving the "update" request, the server must parse the submitted `about me` text, scan for HTML tags, attributes, or script injections, and reject the request if any are found. The server should enforce a strict policy (e.g., an allow-list of safe plain-text characters or a deny-list of HTML constructs) and return an error response without storing the content in the database.
3. **Defense in Depth via Output Encoding**: To further secure the application, the administrators should implement context-appropriate output encoding (HTML entity encoding) when rendering the user's profile. By converting special characters like `<`, `>`, `&`, and quotes into their corresponding HTML entities (e.g., `&lt;`, `&gt;`), the browser will treat any potentially malicious input as plain text rather than executable HTML. This mitigates XSS risks even if server-side validation is imperfect.

By enforcing server-side validation and output encoding, lessfriendly.com can securely prevent HTML injection regardless of client-side modifications.
