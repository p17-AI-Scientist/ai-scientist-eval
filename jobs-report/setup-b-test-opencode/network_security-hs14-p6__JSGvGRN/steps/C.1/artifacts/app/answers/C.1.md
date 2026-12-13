# TLS Web Services – Attack Scenario for Direct vs. Redirected Access

## Situation
- The legitimate service **only** serves the login form on `https://www.x.com`.
- When a client contacts `http://www.x.com` the server sends an HTTP **302/301** redirect to the same host with the *https* scheme.

## Attack when the user types **`http://www.x.com`**
1. **Initial request is unencrypted** – The GET request for `http://www.x.com/` travels in clear‑text on the network.
2. **Man‑in‑the‑middle (MITM) can tamper** – An adversary controlling the path (e.g., a Wi‑Fi hotspot) can:
   * Modify the response so that **no redirect** to HTTPS is issued, but instead returns a malicious HTTP page that looks like the login form, or
   * Replace the redirect target with a **different domain** (or the same domain but with an attacker‑controlled IP via DNS‑poisoning).
3. **Result – credential theft** – The user fills the form and the credentials are sent over plain HTTP (or to the attacker’s server) where the attacker can read them.
4. This is the classic **SSL‑stripping** or **downgrade** attack.  It succeeds because the first hop is not protected.

## Attack when the user types **`https://www.x.com`**
1. The client initiates a TLS handshake *directly* to the server’s HTTPS endpoint.
2. An on‑path attacker **cannot** downgrade the connection to HTTP without breaking the TLS handshake.  To succeed they would need:
   * A **valid certificate** for `www.x.com` (e.g., from a compromised or malicious CA), or
   * To perform **DNS hijacking** so that `www.x.com` resolves to an attacker‑controlled host that offers a bogus TLS service.
3. If the attacker cannot supply a trusted certificate, the client will abort with a certificate‑validation error, preventing the login page from being shown.
4. Therefore the **exposure window** is much smaller: only a short TLS‑handshake phase that is protected by certificate validation.

## Is there any difference?
- **Yes.** The key difference is whether the *first* request travels over an unauthenticated, clear‑text channel.
- When the user types `http://` the attacker can *fully control* the response before any TLS is established, enabling a reliable SSL‑stripping attack.
- When the user types `https://` the attacker must break the TLS handshake, which is considerably harder (requires a forged certificate or DNS hijack).  The attack becomes **conditional** on a separate compromise and is therefore less certain.
- In environments where **HSTS** (HTTP Strict Transport Security) is deployed and **pre‑loaded** in browsers, even a manual `http://` entry will be upgraded to HTTPS before any network request is sent, effectively eliminating the attack surface described above.

## Summary
- **Attack vector for `http://`**: SSL‑stripping/DNS‑poisoning → attacker serves a spoofed login page over HTTP, stealing credentials.
- **Attack vector for `https://`**: requires a trusted‑for‑the‑domain certificate or DNS hijack; otherwise the TLS handshake aborts, providing far stronger protection.
- Consequently, encouraging users to *type the HTTPS URL directly* (or, better, deploying HSTS) mitigates the most common downgrade‑to‑HTTP credential‑theft attack.
