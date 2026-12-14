# Question C.1 — Attack Differences: https://www.x.com vs http://www.x.com

## Is There a Difference?

Yes, there is a significant difference in the attack surface between typing `http://www.x.com` and `https://www.x.com`. The core distinction is that **the initial connection is unencrypted when starting with `http://`**, giving an active network attacker an opportunity to intercept and manipulate the traffic before any TLS handshake ever occurs.

---

## Attack When Typing `http://www.x.com`

### Primary Attack: SSL Stripping (Downgrade Attack)

When the user types `http://www.x.com`, the client sends a plaintext HTTP request to the server. An attacker positioned on the network path (e.g., a rogue Wi-Fi access point, compromised router, or ISP-level MITM) can perform the following:

1. **Intercept the plaintext HTTP request** — since the connection is unencrypted, the attacker reads the destination URL.
2. **Block or alter the redirect** — the legitimate server would normally respond with a `301` or `302` redirect to `https://www.x.com`. The attacker can:
   - **Block the redirect entirely**, forcing the user to remain on the insecure HTTP connection. Any form fields (including the login dialog) are then transmitted in plaintext, and the attacker can capture the credentials.
   - **Serve a fraudulent redirect**, pointing the user to `https://attacker-controlled-site.com` (which mimics the bank's login page), harvesting credentials via a phishing site.
3. **Strip HTTPS from all page content** (if the user somehow reaches an HTTPS page via the redirect) — even if the initial request to `http://` is successfully redirected to `https://`, the attacker can intercept the plaintext HTTP response from the server and rewrite all links on the page from `https://` to `http://`. Every subsequent click by the user is then made over insecure HTTP, and credentials submitted on later pages are exposed.

This attack is known as **SSL stripping** (or the **SSLstrip attack**, described by Moxie Marlinspike in 2009). The attacker maintains two simultaneous connections: an unencrypted HTTP connection to the client and an encrypted HTTPS connection to the server, forwarding traffic between them. To the user, everything appears to work normally, but the credentials are sent in cleartext.

### Secondary Attack: Credential Interception in Plaintext

Even without redirect manipulation, if the user is forced to stay on the HTTP version of the site, **all data transmitted — including the login form, username, password, and session cookies — is sent in plaintext** and can be trivially captured by any network observer.

---

## Attack When Typing `https://www.x.com` Directly

When the user directly types `https://www.x.com`, the initial request is already encrypted with TLS. This eliminates the SSL stripping attack vector entirely, because **there is no plaintext HTTP request for the attacker to intercept and downgrade**.

However, the user is still vulnerable to:

1. **DNS-based attacks**: If the attacker has poisoned the user's DNS cache or controls the DNS resolver, the domain `www.x.com` could resolve to the attacker's IP address. The attacker could then present a **forged TLS certificate** for `www.x.com`. If the certificate is self-signed or issued by an untrusted CA, the browser will display a warning. However, a non-technical user might dismiss the warning and proceed, falling for the phishing attack.

2. **Compromised or rogue CA**: If a certificate authority included in the browser's trust store is compromised or malicious, the attacker can obtain a valid-looking certificate for `www.x.com`, making the TLS connection appear legitimate. This is essentially what happened in the DigiNotar incident (2011).

3. **SNI-based observation**: In the presence of SNI (Server Name Indication), the attacker can learn which server the user is connecting to during the TLS ClientHello, even if the rest of the connection is encrypted. This reveals the user's intent without breaking confidentiality.

---

## Key Difference Summary

| Aspect | `http://www.x.com` | `https://www.x.com` |
|---|---|---|
| Initial connection | Plaintext HTTP | Encrypted TLS |
| SSL stripping possible? | **Yes** — attacker can intercept, block, or rewrite the redirect | **No** — connection is already encrypted |
| Credential interception | **Trivial** — sent in plaintext | Only possible if TLS is broken (compromised CA, user bypasses cert warning, or protocol-level vulnerability) |
| User awareness | User may not notice they are on HTTP | User sees the browser padlock and `https://` prefix |

---

## Mitigations Worth Mentioning

- **HSTS (HTTP Strict Transport Security)**: If the user has previously visited the site over HTTPS and received an `Strict-Transport-Security` header, the browser will automatically upgrade any `http://` request to `https://`, mitigating the initial SSL stripping attack on the first request. However, HSTS requires a prior visit to be effective, and the first visit remains vulnerable.
- **HTTPS-Only Mode**: Modern browsers offer an HTTPS-only mode that prevents any `http://` connection attempts.
- **Preloaded HSTS**: Browsers ship with a list of domains that always use HTTPS, eliminating the first-visit vulnerability entirely.

---

## Conclusion

The fundamental difference is that typing `http://www.x.com` starts an **unencrypted connection**, exposing the user to SSL stripping, credential interception, and redirect manipulation. Typing `https://www.x.com` directly encrypts the initial request and eliminates these downgrade attacks, though it does not fully eliminate all MITM vectors (such as compromised CAs or DNS spoofing combined with a valid forged certificate). The redirect mechanism from `http://` to `https://` is itself a security risk because it operates over plaintext and can be intercepted or subverted by an attacker.
