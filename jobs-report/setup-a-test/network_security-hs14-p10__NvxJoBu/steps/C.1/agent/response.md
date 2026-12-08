

```markdown
# Answer to Question C.1

Eve can bypass the client-side HTML check by **disabling JavaScript** in her browser or by using an **HTTP intercepting proxy** (such as Burp Suite or OWASP ZAP).

## Method

1.  **Disabling JavaScript**: Eve configures her browser to disable JavaScript execution. When she attempts to update her "about me" page, the client-side validation script will not run. Consequently, the browser will proceed to send the HTTP POST request to the server with the malicious HTML payload included in the form data.
2.  **Intercepting Requests**: Alternatively, Eve can use a proxy tool to intercept the communication between her browser and the server. She can modify the outgoing request to ensure it contains the HTML payload, or she can disable JavaScript in her browser to force a raw submission and then forward the request via the proxy.

## Rigorous Reasoning

*   **Client-Side Validation is Untrusted**: The problem states that the validation is performed by a "client-side script." In web security, the client (browser) is considered an untrusted environment. Any validation logic executed on the client is intended for User Experience (UX) feedback, not security enforcement. Because Eve controls the execution environment (her browser), she can prevent the validation script from executing by disabling JavaScript or by manipulating the request traffic.
*   **Server-Side Trust and Lack of Sanitization**: The mechanism described implies that the server relies on the client to report that the content is safe. "If the script detects HTML content, it will show an error message instead of sending the content to the server." This confirms that if the script *does not* detect (or run), the content *will* be sent. Unless the server is also configured with strict server-side validation to strip or reject HTML tags, it will accept the request and store the malicious content in the database.
*   **Conclusion**: By bypassing the client-side check, Eve successfully transmits the HTML payload to the server. The server, trusting the client's submission in the absence of internal validation, stores the content. When other users view the profile, the browser renders the stored HTML, resulting in a Stored XSS vulnerability.
```