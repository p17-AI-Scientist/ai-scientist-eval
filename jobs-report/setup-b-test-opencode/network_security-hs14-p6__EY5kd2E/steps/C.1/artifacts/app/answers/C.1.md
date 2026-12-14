# TLS Web Services – Attack Scenario for Direct HTTP vs. Direct HTTPS

## Scenario recap
* **Bank domain:** `x.com`
* **Intended behavior:** A request to `http://www.x.com` is immediately redirected (via a 301/302) to the TLS‑protected URL `https://www.x.com`.
* **Goal of the bank:** Ensure that the username/password form is only ever displayed over an encrypted channel.

## A possible man‑in‑the‑middle (MITM) attack
### 1. When the user types **`http://www.x.com`**
1. The browser opens an **unencrypted TCP connection** to the IP address obtained from DNS.
2. An active network attacker (e.g., on the same Wi‑Fi, ISP, or a malicious router) can:
   * **Intercept the HTTP request** before it reaches the legitimate server.
   * **Replace the server’s 301/302 redirect** with a *malicious* redirect to a phishing page that the attacker controls, e.g. `http://evil‑phish.com/login`.
   * **Or perform an SSL‑stripping attack** (Moxie Marlinspike, 2009): the attacker forwards the request to the real bank, receives the HTTPS response, strips the TLS layer, and sends the HTML over HTTP back to the victim.
3. The victim receives a page that *looks* like the bank login form, but it is delivered over **plain HTTP**.   The attacker can capture the submitted credentials in clear text.
4. Because the initial request never used TLS, **no certificate verification occurs**, so the attacker does not need a valid certificate for `www.x.com`.

### 2. When the user types **`https://www.x.com`**
1. The browser immediately starts a **TLS handshake** with the server (or with the attacker, if the attacker can supply a fraudulent certificate).
2. **If the attacker does not have a valid certificate** for `www.x.com` (i.e., cannot compromise a trusted CA), the TLS handshake will fail and the connection is aborted. The attacker cannot inject a plain‑HTTP login page because the client expects an encrypted channel from the outset.
3. The only realistic MITM vector is **DNS or routing hijacking** that points `www.x.com` to the attacker’s IP. Even then, the attacker must present a certificate that the client will accept. Unless a CA is compromised or the client trusts a malicious root, the attack will be detected.

## Difference between the two entry points
| Entry point | Exposure | Required attacker capability |
|-------------|----------|------------------------------|
| `http://www.x.com` | **High** – the first request is plaintext and can be altered. | Ability to sniff/modify traffic (no certificate needed). |
| `https://www.x.com` | **Low** – the connection is encrypted from the start. | Must provide a **valid certificate** for `www.x.com` (CA compromise, stolen private key, or a client‑side trust store manipulation). |

Thus the **principal difference** is that the HTTP version gives the attacker a *free, unauthenticated* window to mount a redirect or SSL‑stripping attack, whereas the HTTPS version removes that window.  The bank’s reliance on an automatic HTTP→HTTPS redirect does **not** protect users who first request the insecure URL; the redirect itself can be subverted.

## Mitigations (briefly, for completeness)
* **HSTS (HTTP Strict Transport Security):** The server sends the `Strict‑Transport‑Security` header over HTTPS, causing browsers to remember that the host must always be accessed via HTTPS, eliminating the insecure first request for future visits.
* **Preloaded HSTS list:** Inclusion of `www.x.com` in browsers’ built‑in HSTS preload list removes the need for an initial HTTP request entirely.
* **TLS‑only cookies and `Secure` flag** to ensure credentials are never sent over HTTP.

---

**Conclusion** – Typing the insecure `http://` URL exposes the user to a MITM attack that can replace the redirect or strip TLS, allowing credential theft. Typing the secure `https://` URL bypasses that vulnerable step, provided the attacker cannot present a trusted certificate. The difference lies in the presence or absence of an unauthenticated, plaintext request.