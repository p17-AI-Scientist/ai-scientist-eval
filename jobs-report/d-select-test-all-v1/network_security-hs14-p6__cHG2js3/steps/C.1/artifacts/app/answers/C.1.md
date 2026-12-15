# Question C.1 — TLS Attack: `https://www.x.com` vs `http://www.x.com`

## Difference in User Experience and Security

When a user types **`https://www.x.com`** versus **`http://www.x.com`**, the two scenarios differ significantly in their security posture. While both may ultimately land the user on a TLS-protected page, the *path* they take to get there exposes them to different classes of attacks.

---

## Scenario 1: Typing `https://www.x.com` (Direct TLS)

The client initiates a TLS handshake with the server using the `CONNECT` method or an encrypted `GET` request. All subsequent data—including credentials—is encrypted end-to-end under a negotiated session key.

**Residual risk (minor):** If the client does not have a pre-cached certificate pin or HSTS policy, an attacker who controls the network path could still attempt a MITM attack by presenting a fraudulent certificate during the TLS handshake. However, a well-configured browser would show a certificate error, and the user would be warned before proceeding.

---

## Scenario 2: Typing `http://www.x.com` (HTTP Redirect to HTTPS)

The client sends a **plaintext** HTTP request. The server responds with a **3xx redirect** (e.g., `301 Moved Permanently` or `302 Found`) pointing to `https://www.x.com`. The client then follows the redirect and establishes a TLS connection.

**Critical vulnerability:** The initial HTTP request and the redirect response are both transmitted in cleartext, allowing a man-in-the-middle (MITM) attacker to observe and modify both.

---

## The Attack: SSL Stripping (Man-in-the-Middle)

The classic and most significant attack applicable to Scenario 2 but **not** to Scenario 1 is **SSL stripping** (originally described by Moxie Marlinspike).

### How SSL Stripping Works

1. **Interception.** An attacker positioned on the network path (e.g., on a public Wi-Fi) intercepts the client's initial plaintext HTTP request to `http://www.x.com`.

2. **Blocking/suppressing the redirect.** Instead of letting the legitimate redirect (`302 → https://www.x.com`) reach the client, the attacker drops or suppresses it.

3. **Serving a fake page.** The attacker sends a fake HTML page to the client that looks identical to the bank's login page, but whose URLs for forms, resources, and links all point back to the attacker (or to the attacker's own MITM TLS proxy).

4. **Credential harvesting.** The user types their username and password into the attacker's forged page. Since the user believes they are on the real bank's site (the page looks correct), they submit their credentials.

5. **Forwarding (optional).** The attacker can then forward the credentials to the real bank via a legitimate TLS connection, continuing the MITM session without the user noticing—allowing the attacker to monitor all subsequent activity, not just the login.

### Why This Attack Fails Against Direct HTTPS

When the user types `https://www.x.com`, the initial request itself is encrypted. An attacker **cannot**:
- Observe the request being made.
- Intercept the TLS handshake in a meaningful way (without already possessing a trusted certificate or exploiting certificate validation flaws).
- Serve a fake page that appears to come from `https://www.x.com` because the encrypted channel guarantees authenticity.

---

## Additional Attack Vectors Specific to HTTP

Beyond SSL stripping, an attacker who intercepts `http://www.x.com` can also:

| Attack | Description |
|---|---|
| **Redirect manipulation** | The attacker modifies the `Location:` header in the server's redirect response to point the user to a phishing site (e.g., `https://www.x.com.attacker.com` or a completely fake site). |
| **Credential interception** | If the bank's login page is served over the initial HTTP connection (before redirecting to HTTPS), the attacker directly reads the username and password in cleartext. |
| **Cookie theft** | If any session cookies were set over HTTP, they can be read and hijacked. |
| **JS/resource injection** | The attacker can inject malicious JavaScript or replace resources (CSS, images) to create a convincing phishing page or steal data on the client side. |

---

## Conclusion

There **is a significant difference** between typing `https://www.x.com` and `http://www.x.com`:

- **`https://www.x.com`** provides immediate end-to-end encryption, making eavesdropping, tampering, and credential interception infeasible for a passive or active network attacker.

- **`http://www.x.com`** is vulnerable to **SSL stripping** and related man-in-the-middle attacks. The plaintext initial exchange and redirect allow an attacker to intercept the communication, suppress the HTTPS redirect, and serve a forged login page to harvest credentials. This is a well-known and practical attack, especially on untrusted networks like public Wi-Fi.

**Best practice:** Users should always initiate connections over HTTPS directly, and websites should also deploy **HSTS** (HTTP Strict Transport Security) to prevent even the possibility of HTTP-based attacks.
