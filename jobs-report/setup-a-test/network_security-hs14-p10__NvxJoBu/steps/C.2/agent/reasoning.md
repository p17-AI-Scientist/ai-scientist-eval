The user wants me to answer Question C.2 of the exam.
Question C.2 asks: "How can the administrators of lessfriendly.com prevent that?" (referring to bypassing the client-side HTML check in Question C.1).

Context from C.1:
- The website allows editing an "about me" page.
- Client-side script checks for HTML and blocks it.
- Bypassing the client-side script allows HTML to be sent to the server.

The problem with the current implementation is relying solely on client-side validation.
To prevent the bypass discussed in C.1, the server-side validation must implement the same check.

Answer structure:
1.  **Server-Side Input Validation**: The primary defense is to implement the HTML checking logic on the server. Even if the client-side script is disabled or bypassed, the server will reject the request if it contains HTML tags.
2.  **Output Encoding / Sanitization**: While input validation prevents the storage of malicious scripts, it is also standard practice to sanitize allowed HTML or ensure output encoding if certain HTML is desired. However, the goal here is explicitly "HTML content is not allowed." So, the server must parse the input and strip or reject any HTML tags (e.g., `<`, `>`, `/`, `<script>`) before saving to the database.
3.  **Defense in Depth**: Explicitly mentioning that client-side validation should only be for UX, while server-side validation is the security boundary.

Drafting the response:
-   **Step 1:** Server-side validation. The server must parse the `about me` input.
-   **Step 2:** Rejection or Sanitization. If HTML is detected, the server must either reject the request (returning an error like the client did) or strip the HTML tags before saving.
-   **Reasoning:** The client is untrusted. Security controls cannot reside solely on the client. If the server trusts the client's "clean" check without verifying the actual content, it is vulnerable to the bypass method described in C.1.

Let's refine the wording to be "rigorous" as per the instructions.

*Draft:*
To prevent the bypass described in Question C.1, the administrators must implement **server-side input validation**.

**Rigorous Reasoning:**
1.  **Untrusted Client**: In web architecture, the client (browser) is inherently untrusted. Client-side checks (like the JavaScript validation mentioned) are meant solely for User Experience (UX), not security. Attackers can easily bypass them by disabling JavaScript or manipulating network requests.
2.  **Server-Side Enforcement**: The server acts as the security boundary. It must independently verify all incoming data before processing or storing it. Even if the client-side script does not run or is bypassed, the server code must inspect the `about me` string for prohibited characters (such as `<`, `>`, `/`) or specific HTML tags.
3.  **Action**: If the server detects HTML content, it must refuse to save the content to the database, returning an appropriate error message to the client. This ensures that regardless of the client's behavior, malicious HTML cannot be stored on the server.

This covers the requirement perfectly.

Format: Markdown file content.

One more check on the prompt: "How to submit... Write your complete answer to `/app/answers/C.2.md`..."

Final check on content:
- Question asks how admins can prevent the bypass (client-side check failure).
- Answer: Server-side validation.
- Reasoning: Client is untrusted. Security must happen at the trust boundary (server).

Looks good. Proceed to generate output.
