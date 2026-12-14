# Attack Scenarios for `https://www.x.com` vs. `http://www.x.com`

## 1. Typing **`https://www.x.com`**
- The browser performs a DNS lookup, contacts the resolved IP address, and immediately starts a TLS handshake.
- An active attacker who can control the network (e.g., ARP‑spoofing, rogue Wi‑Fi) may try to present a **fake TLS certificate**.
- The browser will show a certificate‑validation warning.  If the user **ignores the warning** and proceeds, the attacker can:
  1. Decrypt the TLS session (because the attacker controls the private key for the bogus certificate).
  2. Serve a counterfeit login page and harvest the username/password.
- **Key point:** Because the client explicitly requested HTTPS, there is **no opportunity for a downgrade**; the attack hinges entirely on the user’s willingness to bypass the TLS warning.

## 2. Typing **`http://www.x.com`**
- The client first makes an **unencrypted HTTP request**.
- The legitimate server would normally respond with a **301/302 redirect** to `https://www.x.com`.
- An attacker who can intercept this initial request can perform one of the following:
  1. **SSL‑stripping (downgrade) attack** – the attacker suppresses the redirect and instead returns an HTTP page that mimics the login form.  The victim submits credentials over clear‑text HTTP, which the attacker captures.
  2. **DNS hijacking / malicious server** – the attacker points `www.x.com` to a server they control, which serves a fraudulent HTTP login page without ever redirecting to HTTPS.
- Because the connection never upgrades to TLS, the user never sees a certificate warning, making the attack highly effective if the user expects a secure login page.

## 3. Comparison / Difference
| Entry method | Initial traffic | Main attack vector | Requirement for success |
|--------------|----------------|-------------------|--------------------------|
| `https://...` | Direct TLS handshake (encrypted) | Certificate‑validation bypass (user ignores warning) | User must accept an invalid certificate |
| `http://...`  | Plain‑HTTP request (unencrypted) | SSL‑stripping or DNS hijack, phishing over HTTP | Attacker must control the network/DNS; no user warning needed |

**Conclusion:** Typing the HTTPS URL removes the vulnerable, unauthenticated HTTP step and therefore prevents SSL‑stripping attacks. The remaining risk is a MITM that convinces the user to ignore a TLS warning. When the user types the HTTP URL, an attacker can silently downgrade the connection and capture credentials without triggering any TLS warnings.