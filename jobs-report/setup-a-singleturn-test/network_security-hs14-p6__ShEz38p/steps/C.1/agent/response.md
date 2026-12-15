

**Attack:** SSL Stripping (Man-in-the-Middle Downgrade Attack)

**Is there a difference?** Yes, there is a critical difference in how the connection is initiated and the resulting security guarantees.

**Explanation:**
When you type **`https://www.x.com`**, the browser immediately initiates a TLS handshake. The connection is encrypted and the server's identity is authenticated via a digital certificate from the very first packet exchanged. This protects the session from eavesdropping and active tampering from the start, assuming the certificate validates correctly.

When you type **`http://www.x.com`**, the initial request is transmitted as unencrypted plaintext. Given that the bank's server is configured to automatically redirect HTTP traffic to HTTPS, an attacker positioned on the network path can intercept this initial request and the subsequent redirect response. The attacker can then perform an **SSL stripping attack**: instead of allowing the client to connect to the real server over TLS, the attacker intercepts the redirect and sends a response that keeps the client on `http://www.x.com` (or acts as a transparent proxy that terminates the client's HTTP connection and opens a separate HTTPS connection to the real server). 

As a result, the victim's browser never establishes a secure connection with the bank. The victim enters their username and password into a form that is transmitted in cleartext to the attacker. The attacker can capture these credentials outright, or optionally forward them to the legitimate server to avoid suspicion. Thus, typing `http://` allows an active attacker to downgrade the connection to plaintext and steal credentials, whereas typing `https://` enforces encryption from the start.