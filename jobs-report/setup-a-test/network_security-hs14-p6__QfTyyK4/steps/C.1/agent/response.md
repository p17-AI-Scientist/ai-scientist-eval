

**Attack: SSL Stripping (Downgrade Attack)**

The attack is known as **SSL Stripping**. It exploits the fact that the initial connection for `http://www.x.com` is unencrypted and the server responds with a redirect to the secure `https://` version.

**Mechanism of the Attack:**
1.  **Interception of Plaintext Request:** When the user types `http://www.x.com`, the client sends an unencrypted HTTP request. An attacker performing a Man-in-the-Middle (MITM) attack on the network can intercept this request because it is sent in cleartext.
2.  **Interception of Redirect:** The bank's server responds to the HTTP request with a redirect (e.g., HTTP 301 or 302) pointing to `https://www.x.com`. The attacker intercepts this response.
3.  **Blocking the Upgrade:** The attacker prevents the client from following the redirect to the secure HTTPS URL.
4.  **Maintaining Plaintext Connection:** The attacker maintains a plaintext HTTP connection with the client. Since the bank's server supports HTTP (to facilitate the redirect), the attacker can relay the client's requests to the server over HTTP.
5.  **Credential Theft:** As the user enters their username and password, this sensitive data is transmitted in plaintext to the attacker. The attacker can capture these credentials or modify the login page before forwarding it to the server.

**Difference with `https://www.x.com`:**
Yes, there is a significant difference. If the user types `https://www.x.com` directly:
1.  **Immediate Encryption:** The client initiates a TLS handshake immediately upon connecting. The connection is encrypted end-to-end from the first packet, preventing the attacker from reading the credentials in transit.
2.  **Resistance to Downgrade:** The client explicitly requests a secure channel, making it much harder for an attacker to strip the encryption without detection.
3.  **HSTS Protection:** In practice, banking sites use HTTP Strict Transport Security (HSTS). If the user types `https://`, the browser establishes a secure link. If the user types `http://`, an HSTS-enabled browser would block the connection entirely or force an upgrade automatically before any network traffic occurs, whereas typing `http://` on a non-HSTS compliant browser (or before HSTS is learned) triggers the vulnerable plaintext exchange described above.

Thus, typing `http://` exposes the user to the risk of the initial request and redirect being intercepted and downgraded, while typing `https://` enforces immediate confidentiality and integrity.