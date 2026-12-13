**/app/answers/C.1.md**

```markdown
## Attack Scenario: HTTP vs. HTTPS entry points

### 1.  What the bank does  

* The bank’s DNS resolves **both** `http://www.x.com` and `https://www.x.com` to the same IP address.  
* A plain‑HTTP request to `http://www.x.com` is answered with a **302/307 Redirect** (or an HTTP 301) to `https://www.x.com`.  
* The HTTPS endpoint terminates a TLS session and serves the login page.

### 2.  Possible attack when the user types **`http://www.x.com`**

The attacker controls a **network‑level man‑in‑the‑middle** (e.g. a malicious Wi‑Fi hotspot, a compromised router, or an ISP that performs traffic manipulation).  
The classic attack in this situation is **SSL‑Stripping** (M. Moxie Marlinspike, 2009):

| Step | Action performed by the attacker |
|------|-----------------------------------|
| **a.** Intercept the initial TCP connection to port 80. | The victim’s browser sends an HTTP GET for `http://www.x.com/`. |
| **b.** Prevent the genuine 302→HTTPS redirect. | The attacker drops the server’s redirect response (or replaces it) and instead serves a **crafted HTTP page** that looks identical to the bank’s login page. |
| **c.** Collect credentials. | The victim types username/password into this HTTP page; the attacker reads them in clear text. |
| **d.** Optionally forward the request to the real server over TLS. | The attacker can act as a proxy: forward the POST to `https://www.x.com` (so the victim’s session still appears to be “logged in”), while already having the credentials. |

**Why it works:** The victim’s browser never sees a secure connection (the URL bar shows `http://`), so the attacker does not need to break TLS. The only guarantee that a secure channel will be used is the **redirect**, which the attacker is free to suppress.

### 3.  Possible attack when the user types **`https://www.x.com`**

If the user explicitly types `https://` (or clicks a trusted HTTPS bookmark), the first TCP handshake is made **directly to port 443**. The attacker can still try the following, but they are **far less effective**:

| Attack | Feasibility |
|--------|--------------|
| **SSL‑stripping** | **Impossible** – there is no initial HTTP request to tamper with; the browser already expects TLS. |
| **DNS hijacking / malicious redirection** | Possible: the attacker could poison the DNS cache or spoof the response so that `www.x.com` resolves to an IP under the attacker’s control. The victim would then establish TLS with the attacker’s server. If the attacker can present a **valid certificate** (e.g. via a compromised or rogue CA, or by using a self‑signed certificate that the user accepts), the attack succeeds. |
| **Certificate‑pinning bypass** | If the client does not pin the certificate, a rogue certificate is sufficient. Otherwise the attack fails. |
| **Mixed‑content injection** | Once the TLS session is established, the attacker cannot inject content without breaking integrity (the MAC or AEAD tag would fail). |

Thus, the only realistic attack vector when the user enters `https://` is **pre‑TLS compromise** (DNS or CA compromise). The attacker cannot rely on the redirect‑based downgrade.

### 4.  Is there any difference?

| Aspect | `http://www.x.com` (redirect) | `https://www.x.com` (direct) |
|--------|------------------------------|------------------------------|
| **Primary threat** | **SSL‑Stripping** – the attacker can replace the redirect with a fraudulent HTTP page and steal credentials in clear text. | **Pre‑TLS attacks** (DNS hijacking, malicious certificate) – the attacker must already control name resolution or the PKI to succeed. |
| **User‑visible indicator** | Browser shows an **insecure** `http://` URL; the user may not notice the missing lock icon. | Browser shows a **secure** `https://` URL with the lock icon, making the attack harder to hide. |
| **Mitigation** | HSTS (HTTP Strict Transport Security) and HSTS preload list prevent browsers from accepting the HTTP connection in the first place. | DNSSEC, Certificate Pinning, and vigilance about certificate warnings protect against the remaining threats. |

### 5.  Conclusion

*Typing `http://www.x.com` opens the door to an SSL‑stripping downgrade attack that can harvest credentials without ever touching TLS.*  
*Typing `https://www.x.com` forces an immediate TLS handshake, eliminating the downgrade path; the attacker would then need to compromise DNS or the PKI, which is considerably harder.*  

Therefore, the two entry points are **not equivalent**: the HTTP‑first flow is vulnerable to a classic man‑in‑the‑middle downgrade (SSL‑stripping), whereas the direct HTTPS flow is only vulnerable to attacks that already break the name‑to‑address binding or the certificate trust model. Implementing **HSTS** (and preferably preloading it) eliminates the HTTP entry point, removing the downgrade attack entirely.
