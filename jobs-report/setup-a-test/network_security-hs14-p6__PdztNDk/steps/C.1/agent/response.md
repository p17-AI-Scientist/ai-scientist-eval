

### Attack: SSL/TLS Stripping (HTTP Downgrade Attack)

When a user types `http://www.x.com`, the initial request and the server's response are transmitted in plaintext. Even if the server is configured to send an HTTP `302 Found` redirect to `https://www.x.com`, this redirect response is unencrypted. An active network attacker positioned between the client and the server can perform a **Man-in-the-Middle (MitM) downgrade attack**:

1. The attacker intercepts the plaintext HTTP traffic.
2. Upon receiving the server's redirect response, the attacker either **modifies the `Location` header** to point to a malicious phishing domain, **blocks the redirect entirely** to keep the user on the insecure HTTP channel, or **injects malicious JavaScript** into the HTTP response before forwarding it to the client.
3. Because HTTP lacks confidentiality and integrity guarantees, the attacker can silently alter, drop, or relay packets without detection. If the user proceeds to enter credentials on a modified page or if any data leaks before the redirect processes, it is captured in plaintext.

### Difference & Rigorous Explanation

**Yes, there is a fundamental difference in security posture and attack surface.**

When a user types `https://www.x.com` directly, the client initiates a TLS handshake immediately. The entire session, including the exchange of cryptographic parameters and the transmission of authentication credentials, is encrypted and integrity-protected using symmetric keys derived during the handshake. An attacker cannot:
- **Downgrade the connection:** Breaking TLS encryption or removing the `S` requires defeating asymmetric cryptography or breaking the cipher suite, which is computationally infeasible.
- **Tamper with traffic without detection:** TLS employs MACs or AEAD ciphers that detect any modification to the ciphertext. Any tampering causes cryptographic verification failures.
- **Perform silent MitM:** Without possessing a valid certificate signed by a trusted CA that matches the server's hostname, the client will trigger a certificate validation failure. Modern browsers enforce this by displaying a full-screen, non-bypassable warning, preventing the attacker from seamlessly hijacking the session.

**Conclusion:** Typing `http://www.x.com` exposes the client to plaintext eavesdropping, redirect manipulation, and SSL stripping attacks before the secure channel is established. Typing `https://www.x.com` establishes cryptographic encryption and integrity verification from the very first packet, effectively neutralizing downgrade and MitM attacks for that session.