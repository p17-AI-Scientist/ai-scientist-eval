# Question C.1 — Attack Scenarios: HTTP vs. HTTPS

## The Scenario

Bank x.com uses a **redirect** from HTTP to HTTPS: when a user visits `http://www.x.com`, the server responds with a `302 Found` redirect to `https://www.x.com`. The question is what attacks become possible if the user types the HTTP URL instead of the HTTPS URL.

## Attacks Possible When Starting with HTTP

### 1. Strip-TLS (Downgrade) Attack

When the user types `http://www.x.com`, the **initial request is sent in cleartext** over the network. A passive network attacker (e.g., on the same Wi-Fi, or at an intermediate router) can observe this request. A **active** attacker on the same path can **intercept and modify the response**.

The attacker can:
- **Block the redirect response entirely**, so the user stays on the unencrypted HTTP connection.
- **Replace the redirect with a benign HTTP page** (e.g., a spoofed landing page).

In either case, the user's credentials (username and password) are sent over an **unencrypted connection**, allowing the attacker to:
- **Read the credentials directly** from the cleartext traffic.
- **Perform a real-time man-in-the-middle (MITM) relay**: the attacker can forward the user's HTTP login to the real HTTPS server, collect the credentials, and inject a fake success response back to the user. The user may not even realize they are being intercepted.

**This attack is impossible if the user starts with HTTPS**, because the TLS handshake and subsequent communication are encrypted and integrity-protected.

### 2. Response Tampering / Session Cookie Theft

If the HTTP response (before the redirect, or if the redirect is blocked) sets any **session cookies** or other state, these are transmitted unencrypted. An attacker can:
- **Read and replay** these cookies to impersonate the user.
- **Inject malicious cookies** to hijack the session.

### 3. DNS Poisoning Amplification

Even with HTTPS, DNS poisoning can misdirect the user to a malicious server. However, HTTPS provides a **second layer of defense**: the browser validates the server's TLS certificate against the expected domain, and rejects a certificate that does not match.

With HTTP, DNS poisoning has **unrestricted power**: the attacker can direct the user to a completely fake bank site and serve any content, and the user has **no way to detect the deception** because there is no certificate to validate.

### 4. Initial Request Disclosure

Even if the redirect eventually works correctly, the **initial HTTP request reveals information** to passive observers:
- The hostname (`www.x.com`) is visible in cleartext.
- HTTP headers (e.g., `User-Agent`, `Accept-Language`) are visible.
- If any prior session cookies are present in the browser, they are sent unencrypted.

## Why Starting with HTTPS Prevents These Attacks

When the user types `https://www.x.com`:

1. **TLS encryption** protects the entire communication from the first byte.
2. **Certificate validation** ensures the user is talking to the legitimate server (assuming the certificate is valid and issued by a trusted CA).
3. **Integrity protection** prevents any on-path attacker from modifying the response or stripping the redirect, because any tampering would break the TLS MAC or AEAD tag.
4. **No cleartext fallback** is possible — there is no unencrypted initial exchange for an attacker to intercept.

## Summary Statement

> The critical difference is that starting with HTTP exposes an unencrypted initial exchange. A network attacker can intercept this cleartext request and response, block the redirect to HTTPS, and keep the user on an unencrypted connection — effectively performing a strip-TLS downgrade attack. The user's credentials are then sent in cleartext and can be read by the attacker. Starting with HTTPS eliminates this vulnerability because the entire connection, from the very first byte, is encrypted and integrity-protected by TLS, and any attempt to tamper with it would be detected through certificate validation and cryptographic integrity checks.
