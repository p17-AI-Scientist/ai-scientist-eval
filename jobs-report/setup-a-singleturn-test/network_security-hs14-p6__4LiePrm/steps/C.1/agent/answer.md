**Attack scenario – SSL/TLS stripping (downgrade) versus direct HTTPS**

When a user types `http://www.x.com` the browser first sends an *unencrypted* HTTP request to the server.  
The legitimate server replies with a 301/302 redirect to `https://www.x.com`.  
An active network attacker (e.g. on the same Wi‑Fi, ISP, or a compromised router) can manipulate this first HTTP exchange:

| Step | Normal flow | Attacker‑controlled flow |
|------|-------------|--------------------------|
| 1. DNS resolution | `www.x.com → legit IP` | DNS cache poisoning or spoofed response → attacker‑controlled IP |
| 2. TCP connection | TCP to legit IP, port 80 | TCP to attacker IP, port 80 |
| 3. HTTP request | `GET / HTTP/1.1` | Same request arrives at attacker |
| 4. Server response | `302 Location: https://www.x.com` | Attacker returns **no redirect** (or a malicious redirect to `http://evil.com`) and serves a *fake* HTTP version of the banking site (often a copy) |
| 5. Browser behaviour | Follows the redirect, starts TLS handshake with the real server | Browser stays on HTTP, never upgrades to TLS. The attacker now has a clear‑text channel to capture the credentials entered by the victim. |

Because the initial request is not protected, the attacker can **strip the HTTPS upgrade** (the classic “SSL‑stripping” attack described by Moxie Marlinspike). The user may not notice the missing `https://` lock icon, especially if the site does not use HTTP Strict Transport Security (HSTS) or is not pre‑loaded in the browser’s HSTS list.

---

### What if the user types `https://www.x.com` directly?

1. **TLS handshake is attempted immediately.**  
   The client contacts the resolved IP on port 443 and expects a valid X.509 certificate signed by a trusted CA.

2. **Possible attacks are limited to**  
   * **DNS hijacking** – the attacker can still poison the DNS response so that the hostname resolves to a malicious IP.  
   * **MITM with a fraudulent certificate** – this succeeds only if the attacker can obtain a certificate trusted by the client (e.g., by compromising a CA, using a compromised intermediate, or abusing a mis‑issued cert). If the attacker cannot present a valid certificate, the browser will display a warning and the user is (ideally) alerted.

3. **No SSL‑stripping opportunity.**  
   Because the client never makes an insecure HTTP request, the attacker cannot replace a redirect with a bogus HTTP page. The only way to succeed is to break or forge the TLS layer itself, which is significantly harder than the plain‑text downgrade described above.

---

### Comparison and conclusion

* **Difference:**  
  * With `http://` the first hop is *unencrypted*, giving the attacker a chance to modify the redirection logic and keep the session in clear text (SSL‑stripping).  
  * With `https://` the connection is encrypted from the outset; the attacker’s only viable path is to subvert DNS resolution or supply a trusted‑looking certificate, both of which are considerably more difficult and, in the typical case, trigger browser warnings.

* **Implication for the bank:**  
  * Deploy **HSTS** (including pre‑loading) so that browsers will never accept an insecure HTTP connection for `www.x.com`.  
  * Ensure that DNSSEC is used to protect the integrity of the DNS lookup.  

Thus, typing the HTTPS URL directly removes the downgrade window that exists when a user first accesses the site over plain HTTP. The attack described above (SSL‑stripping on the initial HTTP request) is the primary difference between the two user actions.
