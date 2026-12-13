The user wants me to answer Question C.2 from the exam.
Topic: Network Security, specifically Cross-Site Scripting (XSS) and Input Validation.
Context: lessfriendly.com has a client-side check for HTML in the "about me" field.
Question C.2 (1 point): How can administrators prevent this bypass?

Key concept: Client-side validation is not secure. It can be bypassed easily (as shown in C.1). The only robust way to prevent malicious content from reaching the server or being stored is to perform the validation/sanitization on the server side.

Answer structure:
1.  **Server-side validation/sanitization:** This is the primary and most important fix. The server must validate all incoming data, regardless of whether the client performed a check.
2.  **Input Sanitization:** If HTML is not allowed, the server should strip HTML tags or encode them (e.g., `<` to `&lt;`) before storing or rendering.
3.  **Content Security Policy (CSP):** While not a direct fix for storage, CSP can mitigate the impact if XSS somehow slips through, but for *preventing* the inclusion/stored XSS, server-side sanitization is the key.
4.  **Output Encoding:** When rendering the "about me" section, ensure the content is treated as text, not HTML. This is "Context-aware output encoding".

Since the question asks "How can the administrators... prevent that?" (referring to the bypass of the client-side check), the most direct answer is to implement **Server-Side Validation and Sanitization**.

Drafting the response:
- State clearly that client-side validation is insufficient and must not be relied upon as the sole security control.
- Explain that administrators must implement **server-side validation**.
- Explain **sanitization**: The server should reject the request if HTML tags are present, or sanitize the input by encoding special characters (like `<` and `>`) so they are rendered as text rather than interpreted as HTML.
- Mention **Output Encoding** as a defense-in-depth measure: When displaying the user's profile, the server should encode the stored content so that even if malicious HTML slips through, it is displayed as text.

Refining for "Rigorous reasoning":
- Client-side scripts can be bypassed (as demonstrated in C.1).
- Therefore, the server acts as the source of truth for data integrity.
- The server must inspect the raw HTTP request body.
- If the application logic dictates "No HTML", the server must parse the input, detect HTML syntax, and either reject it or neutralize it.

Final Answer Formulation:
To prevent this vulnerability, administrators must implement **Server-Side Validation and Sanitization**. Relying solely on client-side checks is insecure because clients can be manipulated.

1.  **Server-Side Validation:** The server must independently verify the input received in the HTTP request. It should parse the "about me" field and check for HTML tags. If HTML is detected, the server should reject the request with an error message.
2.  **Input Sanitization/Encoding:** If the system allows for some formatting, it should use a whitelist approach or encode dangerous characters. However, since HTML is strictly forbidden, the server should encode special characters (e.g., replacing `<` with `&lt;` and `>` with `&gt;`) before storing the content in the database. This ensures that any user input is treated as plain text.
3.  **Defense in Depth (Output Encoding):** When rendering the user's profile, the server should ensure that the stored content is escaped before being embedded in the HTML page. This prevents any stored malicious content from being executed by the browser, acting as a final safeguard.

This covers the "prevent that" aspect comprehensively for a 1-point question. I will format it in Markdown.

One minor point: The question asks "How can the administrators... prevent that?".
The "that" refers to Eve including HTML content despite the client-side check.
So the answer is: Perform the check on the server side.

Let's write it out clearly.

**Answer:**
Administrators must implement **server-side validation and sanitization**. Client-side checks are easily bypassed and cannot be trusted as the primary security mechanism.

1.  **Server-Side Validation:** The server must validate all incoming data from the HTTP request, regardless of whether the client performed a check. When the user submits the form, the server should parse the input and scan for HTML tags. If HTML is detected, the server should reject the request.
2.  **Input Sanitization:** The server should encode special characters (such as `<` and `>`) into their HTML entity equivalents (e.g., `&lt;` and `&gt;`) before storing the data in the database. This ensures that the content is treated as plain text rather than executable code.
3.  **Output Encoding:** When displaying the user's profile, the server must ensure that the stored content is encoded. This guarantees that even if malicious content bypasses the input validation, it will be rendered as text by the browser and not executed as HTML.

This is rigorous and correct. I will output this.
One detail: "Give rigorous reasoning for each claim".
Claim: Client-side is insecure. Reasoning: Controlled by the attacker.
Claim: Server must validate. Reasoning: Server is the authority.
Claim: Sanitize/Encode. Reasoning: Prevents interpretation as code.

I will structure it to meet the "rigorous reasoning" requirement.

Final check of the prompt requirements:
- "Write your complete answer to `/app/answers/C.2.md`"
- "Markdown"
- "Rigorous reasoning"

I will produce the content now.
