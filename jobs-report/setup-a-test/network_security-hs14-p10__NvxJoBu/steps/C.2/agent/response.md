

```markdown
# Answer to Question C.2

To prevent the bypass described in Question C.1, the administrators of lessfriendly.com must implement **server-side input validation**.

## Method

The server must inspect the content of the *about me* field in the incoming HTTP request before processing or storing it in the database. If the server detects any HTML tags or prohibited characters (such as `<`, `>`, `/`), it must reject the request and return an error to the user, mirroring the behavior of the client-side script.

## Rigorous Reasoning

1.  **Trust Boundary**: In a web application, the client (browser) is considered an untrusted environment. Any validation logic executed on the client side can be bypassed by an attacker (e.g., by disabling JavaScript or manipulating network traffic). Therefore, the server must serve as the authoritative security boundary.
2.  **Defense in Depth**: Relying solely on client-side validation creates a security vulnerability because the server accepts input based on the client's assurance rather than its own inspection. To ensure data integrity and security, the server must perform its own check against the allowed input model.
3.  **Input Validation**: By parsing the raw input on the server, the administrators ensure that no matter how the data was submitted (via the browser UI, a bypass tool, or a direct API call), any prohibited HTML content will be filtered out or rejected before it is saved to the database. This effectively neutralizes the Stored XSS vulnerability.
```