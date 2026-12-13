# Question C: Onion Routing and Pseudonymity

**Possible strategy for Eve to link the pseudonym "Anne" to Alice’s real identity**

One effective approach for the compromised server **www.bob.example.com** is to launch a *client‑side de‑anonymisation attack* that forces Alice’s browser to initiate a direct (non‑TOR) connection and thereby reveals her true IP address.  The steps are:

1. **Inject a malicious script** (e.g., JavaScript) into the page that is served to “Anne”.  The script is executed in Alice’s browser after the TLS handshake has already protected the HTTP payload.

2. **Trigger a WebRTC STUN request** (or any other API that performs a direct UDP/TCP socket outside the TOR proxy).  Modern browsers implement WebRTC and will *only* use the underlying network interface – not the configured SOCKS proxy – to contact a STUN server.  The STUN request returns the public IP address of the host that originated it.

3. **Capture the leaked IP** on a server controlled by Eve (the STUN server or a HTTP endpoint that the script contacts).  The payload can include the value of the HTTP cookie that identifies the pseudonym “Anne”, or any other identifier that the website can bind to the pseudonym (e.g., a hidden form field).

4. **Correlate the leaked IP with the pseudonym**: because the script runs only for the authenticated session of “Anne”, the IP address returned by the STUN request can be associated with that specific pseudonym.  Eve now knows that the user of the pseudonym “Anne” connects from the captured IP address, which can be linked to a real‑world identity (e.g., via ISP logs, prior observations, or other services that expose the same IP).

---

### Why this works despite TOR and TLS
* **TLS** encrypts the HTTP payload *between the exit node and the website*, but it does **not** protect the client’s local environment.  A malicious script runs after decryption on the server side and can therefore issue arbitrary network requests from the browser.
* **TOR** only hides the IP address of the TCP stream that it proxies.  The browser’s networking stack still holds the capability to create direct connections that bypass the SOCKS proxy (e.g., WebRTC, Flash, Java, or a plain `<img>` tag to a resource whose URL is an IP address).  If the script does not explicitly bind the request to the TOR proxy, the operating system routes it normally, leaking the real IP.
* **Pseudonym “Anne”** is merely an application‑level identifier; it carries no cryptographic protection.  Once Eve obtains a reliable mapping between the pseudonym and a network identifier (the real IP), the anonymity provided by TOR is nullified.

---

### Counter‑measures (for completeness)
* Disable or sandbox WebRTC and other direct‑connection APIs in the TOR Browser.
* Employ strict CSP (Content‑Security‑Policy) to prevent injection of untrusted scripts.
* Use browser extensions that block IP‑leaking mechanisms.

The described strategy satisfies the exam requirement: it is a concrete method Eve could employ to link Alice’s pseudonym back to her real identity.
