The user wants the answer to Question C.2.
Context: lessfriendly.com is a social network that does not allow HTML.
Question C.2 asks how the administrators can prevent Eve from including HTML content, given that client-side validation can be bypassed.

Key concepts in web security regarding input validation:
1.  **Defense in Depth**: Client-side validation is a user experience feature, not a security control.
2.  **Server-side Validation**: The primary place to validate and sanitize/escape user input is on the server.
3.  **Data Escaping/Encoding**: The output should be encoded/escaped so that user input is displayed as text, not executed as code/HTML.

Answer Structure:
1.  **Server-side Validation**: The administrator must implement validation logic on the server that checks the incoming data. This is the direct answer to bypassing client-side checks.
2.  **Input Sanitization/Escaping**: The administrator should either strip HTML tags entirely or encode them (e.g., converting `<` to `&lt;` and `>` to `&gt;`) so the browser renders them as text.
3.  **Context-dependent Output Encoding**: Mention that the encoding strategy should match the context (though for "no HTML allowed", stripping or encoding is the goal).

Drafting the response:
*   Identify the flaw: Relying solely on client-side scripts is insecure because clients can be manipulated.
*   Solution 1: Server-side validation. The server must verify that the input does not contain HTML tags (regex or library checks).
*   Solution 2: Input Sanitization. If HTML is allowed but safe, use a library like DOMPurify (not applicable here since HTML is banned entirely). If HTML is banned, strip tags.
*   Solution 3: Output Encoding. Ensure that whatever is stored is rendered as text (`<` becomes `&lt;`). This handles cases where the input format might be ambiguous.
*   Summary: The definitive fix is server-side enforcement of the policy (no HTML allowed) before storing or rendering.

Refining the answer for the specific question "How can the administrators... prevent that?":
The core answer is to move the validation to the server side.

Steps:
1.  **Server-side validation**: The server must inspect the raw data received in the request (e.g., via `curl` or a modified script) and reject it if it contains HTML tags.
2.  **Input Sanitization / Data Encoding**: Alternatively (or additionally), the server can sanitize the input by escaping HTML entities (e.g., `<` to `&lt;`) before storing or displaying it, ensuring the browser treats it as text rather than markup.

The prompt asks for rigorous reasoning.
Reasoning: Client-side checks can be bypassed (as established in C.1). Therefore, trust must not be placed in the client. The server acts as the final authority on data integrity. By implementing a validation layer on the server, the administrators ensure that even if the client sends malicious input, the server will detect the HTML tags and either reject the request or strip the dangerous content, thus preventing the vulnerability.

Final Answer Construction:
Header: Answer to Question C.2
Content: Explain the failure of client-side trust. Propose Server-Side Validation. Propose Output Encoding.

Double check constraints: "Only this file is graded." "Markdown".

Content:
**Prevention Method: Server-Side Validation and Sanitization**

To prevent the vulnerability described in C.1, the administrators of lessfriendly.com must implement **server-side validation**. Relying on client-side scripts for security is insecure because the client (the user's browser) is under the attacker's control and can be manipulated to bypass these checks.

The specific steps to prevent this are:

1.  **Server-Side Validation**: The server must inspect the data contained in the incoming request (e.g., the payload sent to the update endpoint) regardless of how it arrived. It should parse the input and verify that it does not contain HTML tags or scripts. If HTML content is detected, the server must reject the request and return an error.

2.  **Input Sanitization (Whitelisting/Stripping)**: Alternatively, the server can process the input before storing it. It should strip out all HTML tags or encode special characters (such as converting `<` to `&lt;` and `>` to `&gt;`). This ensures that the data is stored as plain text and will be rendered as text by the browser, neutralizing any attempt to inject executable HTML or JavaScript.

**Reasoning**:
By enforcing these rules on the server side, the application establishes a trusted boundary. Even if a user uses a tool like `curl` or modifies their browser script to bypass the UI, the server remains the final authority. It ensures data integrity and security by refusing to accept or process malicious input, thereby closing the gap created by the insecure client-side check.

This looks solid. I will output the text in the requested format.

One detail: The prompt asks for C.2 specifically. I will provide the answer text block.

Format check:
Write your complete answer to `/app/answers/C.2.md` in Markdown.
Give rigorous reasoning for each claim.

The answer should be self-contained.

Plan:
1. State the primary solution: Server-side validation.
2. Explain why client-side fails (referencing C.1).
3. Detail the mechanism: Parsing request payload on the server, checking for HTML tags.
4. Mention mitigation via encoding (Display encoding) as a complementary or alternative measure depending on strictness (though "HTML content is not allowed" suggests validation/sanitization).

Let's stick to Validation as the primary "Prevention" and Sanitization as the handling.

Draft:
### Answer to Question C.2

**Solution: Server-Side Validation**

The administrators can prevent this by implementing **server-side validation** for all incoming user data.

**Reasoning:**
The vulnerability exploited in Question C.1 exists because the application relies on client-side JavaScript to filter malicious input. Client-side validation is inherently insecure because it runs on the user's device, which the attacker (Eve) can manipulate or bypass entirely (e.g., via direct HTTP requests). Therefore, the server must be the ultimate source of trust.

To fix this, the administrators should implement the following on the server:
1.  **Inspection**: When the server receives a request to update the profile (e.g., via the `/update` endpoint), it must parse the request body directly, ignoring any checks performed by the client.
2.  **Verification**: The server-side code should scan the input string for the presence of HTML tags (such as `<script>`, `<img>`, etc.).
3.  **Enforcement**: If HTML content is detected, the server must reject the request and return an error message to the client. If the input is valid plain text, it is accepted and stored.

Additionally, the administrators can implement **Input Sanitization** (or Output Encoding) as a defense-in-depth measure. The server can automatically escape special characters (e.g., converting `<` to `&lt;`) before storing or rendering the data, ensuring that even if the input is not explicitly stripped, it will be rendered as plain text by the browser rather than executable HTML.

This seems complete and rigorous.

Wait, I should check the point value. 1 point.
So, a concise but complete answer is needed.
"Server-side validation" is the key phrase.
"Sanitization" is a good add-on.

Final Polish:
Focus on the separation of client and server trust.
Client = User Control.
Server = Admin Control.
Therefore, check at Server.

Resulting text:
### Answer to Question C.2

To prevent the bypass described in Question C.1, the administrators must implement **server-side validation**.

**Reasoning:**
The vulnerability exists because the application trusts the client-side script to enforce the security policy. Since the client runs in an environment controlled by the user (Eve), it can be manipulated or bypassed. Therefore, the application must enforce the "no HTML" rule on the server side, which is the trusted authority.

The specific steps are:
1.  **Server-Side Inspection**: When the server receives the data update request (regardless of whether it comes from the UI or a tool like `curl`), it must parse the input content.
2.  **Content Verification**: The server must check the content for the presence of HTML tags or scripts.
3.  **Rejection**: If HTML content is detected, the server must reject the request entirely.

Additionally, the administrators can implement **input encoding** (escaping special characters like `<` and `>` into `&lt;` and `&gt;`) before storing the data. This ensures that the content is treated as text by the browser, providing a layer of defense even if a specific HTML tag slips through validation.

This covers it.

One small check: Question C says "HTML content is not allowed". So validation is the strict enforcement. Sanitization is a fallback or implementation detail. I will emphasize validation.

Final output generation.
No code block wrapping for the final output, just the text.
Wait, instructions say: "Write your complete answer to `/app/answers/C.2.md`".
Since I cannot write files, I provide the text content that goes into that file.
The user prompt says "Your reply is saved verbatim as that file."

Okay, let's write the markdown.

```markdown
### Answer to Question C.2

**Solution: Server-Side Validation**

To prevent the vulnerability described in Question C.1, the administrators must implement **server-side validation** for all user inputs.

**Reasoning:**
The bypass in Question C.1 demonstrates that client-side validation is insufficient because it executes in a user-controlled environment. The user can manipulate the code or bypass the browser interface entirely (e.g., by sending direct HTTP requests). Therefore, the server acts as the only trusted entity capable of enforcing the policy.

To secure the application, the administrators should:
1.  **Validate on the Server**: Instead of relying on the client's JavaScript, the server-side code must inspect the raw data received in the HTTP request payload.
2.  **Enforce the Policy**: The server should parse the input to detect HTML tags or scripts. If any HTML content is found, the server must reject the request and return an error, regardless of whether the client indicated the input was safe.

By moving the security check to the server, lessfriendly.com ensures that malicious content is stopped at the network boundary before it can be stored or processed.
```

This is concise, accurate, and answers the "How" and "Why". It fits the 1 point value well.

One detail from the prompt: "Write your complete answer to `/app/answers/C.2.md`".
I will output the Markdown content.

The prompt is: "You are taking a written university "Network Security" exam."
The output format requested by the system is just the content.
However, the prompt says "Write your complete answer to ...". I will provide the markdown text.

Wait, looking at previous turns, I provided "### Answer to Question A" etc. I will follow that pattern.

One final check on C.2 point value: 1 point.
It's a simple concept. Server-side validation is the standard answer.

Ready.
