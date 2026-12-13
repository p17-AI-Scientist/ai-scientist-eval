

To prevent this vulnerability, administrators must implement **server-side validation and sanitization**. Client-side checks are easily bypassed (as demonstrated in Question C.1) and cannot be trusted as the sole security control. The server acts as the ultimate authority on data integrity and must enforce its own rules.

**1. Server-Side Validation**
The server must independently validate every request it receives. When the user submits the "about me" update, the server should inspect the raw HTTP payload. It must parse the input and scan for HTML tags or scripts. If HTML content is detected, the server should reject the request and return an error, ensuring that the database never receives malicious input.

**2. Input Sanitization (Encoding)**
Even with validation, the system should employ a defense-in-depth strategy using sanitization. Before storing the user's input in the database, the server should encode special characters (such as `<`, `>`, and `&`) into their corresponding HTML entities (e.g., `<` becomes `&lt;`). This ensures that the content is treated as plain text rather than executable HTML, neutralizing any potential payload.

**3. Output Encoding**
Finally, when rendering the user's profile page, the server must ensure that the stored content is properly encoded in the context of the HTML document. By escaping special characters at output time, the server guarantees that even if malicious content bypasses the input validation, the browser will display it as text rather than executing it as code.

**Conclusion:**
The root cause of the vulnerability is the reliance on client-side enforcement. By shifting the validation and sanitization logic to the server side, administrators ensure that malicious content is blocked or neutralized regardless of what the client attempts to send.