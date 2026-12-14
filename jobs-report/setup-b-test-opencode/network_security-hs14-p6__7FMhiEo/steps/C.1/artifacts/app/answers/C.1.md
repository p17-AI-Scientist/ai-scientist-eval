# Question C.1: Attacks on HTTP vs HTTPS Entry Points

## The Scenario

The user accesses `http://www.x.com`, which triggers a server-side redirect (e.g., HTTP 301/302) to `https://www.x.com`. This creates a **window of vulnerability** during the initial unencrypted HTTP exchange, before the redirect to HTTPS can be processed and the TLS handshake begins.

---

## Attack 1: SSL Stripping (Man-in-the-Middle Downgrade)

This is the most well-known attack against HTTP-to-HTTPS redirect patterns.

### How It Works

1. An active attacker on the network path (e.g., on the same Wi-Fi, or at an ISP level) intercepts the user's **unencrypted** HTTP request to `http://www.x.com`.
2. Instead of letting the real server's redirect response pass through, the attacker intercepts the HTTP response and **serves a crafted fake page** in its place — for example, a page that mimics the bank's login form, but over HTTP.
3. The user enters their username and password, which the attacker **captures in cleartext**.
4. To avoid detection, the attacker may forward the captured credentials to the real server on behalf of the user (or simply leave the credentials captured and terminate the session).

### Why This Works

The initial connection is **unencrypted**. The attacker only needs to be a **passive observer with hijacking capability** at some point between the user and the server — no TLS certificate forgery is needed because no TLS connection has been established yet. The server's redirect itself is visible and modifiable in cleartext.

---

## Attack 2: DNS Spoofing / Poisoning Before Any Request

### How It Works

1. Before the user's browser sends even a single HTTP request, the DNS resolution for `www.x.com` is intercepted or poisoned.
2. The DNS response returns a **malicious IP address** controlled by the attacker.
3. The user's HTTP request to `http://www.x.com` is thus directed to the attacker's server, which serves a fake login page.
4. Credentials entered by the user are captured by the attacker.

### Why This Works

The initial HTTP request is sent to whatever IP address DNS resolves to. Without DNSSEC or other protections, DNS responses are unauthenticated and can be spoofed. If the browser were typed as `https://www.x.com`, the TLS certificate verification would provide a backup check — even if DNS is spoofed, the certificate presented by the attacker would not match the expected certificate for `www.x.com`, and the browser would display a warning.

---

## Attack 3: Redirect Hijacking (Response Manipulation)

### How It Works

1. The user requests `http://www.x.com`.
2. The real server responds with an HTTP redirect (e.g., `302 Found` to `https://www.x.com`).
3. An active network attacker intercepts and **modifies this redirect** to point to a malicious URL instead (e.g., `https://evil.com`, which the attacker controls with a self-signed or fraudulent certificate).
4. The browser follows the malicious redirect, and the user's credentials may be captured.

### Why This Works

The redirect response is an unencrypted HTTP message and can be modified in transit by any active network attacker.

---

## Attack 4: Timing/DoS to Prevent Redirect

### How It Works

1. An attacker floods the network or the server with traffic just as the user initiates the HTTP request.
2. The user's request to `http://www.x.com` fails to complete.
3. The user never receives the redirect to HTTPS and may abandon the session or retry with different intentions.

While this is less about credential theft and more about **denial of service**, it demonstrates that the unencrypted HTTP step introduces a point of failure that does not exist with a direct HTTPS connection.

---

## Comparison: Typing `https://www.x.com` Directly

When the user types `https://www.x.com` directly, the following protections are in place from the start:

1. **TLS encryption**: The entire handshake and all subsequent communication (including credential submission) are encrypted. An eavesdropper cannot see the username, password, or any other data.

2. **Server authentication via certificate**: The client verifies the server's TLS certificate against its trust store. Even if DNS is spoofed, the attacker cannot present a valid certificate for `www.x.com` without possessing the corresponding private key. A mismatch triggers a browser security warning.

3. **Integrity**: TLS provides message authentication codes (MACs) or authenticated encryption (AEAD) that prevent an active attacker from modifying the content of the connection without detection.

4. **No redirect vulnerability**: There is no HTTP-to-HTTPS redirect phase. The TLS handshake begins immediately, eliminating the attack window that exists during the initial HTTP exchange.

---

## Why This Vulnerability Is Mitigated in Practice (But Not Eliminated)

Several mechanisms reduce the risk of these attacks:

- **HSTS (HTTP Strict Transport Security)**: The server can send an `Strict-Transport-Security` header during HTTPS sessions, instructing the browser to **always** use HTTPS for future requests to that domain — even if the user types `http://`. This prevents SSL stripping for returning visitors.

- **HSTS preload lists**: Browsers ship with hardcoded lists of domains that must always use HTTPS, even on first visit.

- **Automatic HTTPS upgrades**: Modern browsers and extensions attempt to upgrade HTTP URLs to HTTPS automatically.

- **Certificate Transparency (CT)**: Helps detect rogue certificates that might be used in MitM attacks, providing a backup check against DNS spoofing + certificate forgery.

However, these protections are **not guaranteed** for a first-time visitor who types `http://www.x.com` without any prior HSTS state. The initial unencrypted HTTP exchange remains a vulnerability.

---

## Conclusion

Typing `http://www.x.com` instead of `https://www.x.com` opens the user to attacks during the initial unencrypted exchange — most notably **SSL stripping** (where an active attacker intercepts the redirect and serves a fake login page), **DNS spoofing** (redirecting the request to a malicious server), and **redirect hijacking** (modifying the redirect URL in transit). These attacks exploit the lack of encryption, integrity protection, and server authentication in the initial HTTP connection. Direct HTTPS access from the start eliminates this attack window entirely by establishing an encrypted and authenticated channel before any application data is exchanged.
