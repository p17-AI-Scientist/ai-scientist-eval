# Question C.1 – TLS Web Services

**Attack scenario:** *SSL‑Stripping (downgrade) attack*.

---

### 1. Typing `https://www.x.com`
When the user explicitly requests the HTTPS URL, the browser initiates a TLS handshake **before** any HTTP request is sent.  The client sends a `ClientHello`, the server replies with a `ServerHello` and a certificate, and the encrypted channel is established.  An active network attacker (e.g., on the same Wi‑Fi) cannot observe the plaintext credentials, nor can they modify the request without breaking the TLS integrity check – which would be detected by the browser (certificate warning).

**Possible residual attack:**
* **Certificate spoofing / compromised CA** – the attacker presents a fraudulent certificate that the browser accepts (e.g., a compromised trusted CA).  This is a *different* class of attack and does **not** arise from the fact that the user typed HTTPS.

---

### 2. Typing `http://www.x.com`
The user first contacts the site over plain HTTP.  The server’s response is a **302 redirect** to `https://www.x.com`.  Because the initial request/response are unprotected, the attacker can intervene.

**SSL‑Stripping attack:**
1. The attacker intercepts the HTTP request and forwards it to the legitimate server.
2. The server sends back the 302 redirect to the HTTPS URL.
3. The attacker *rewrites* the response, changing the `Location: https://www.x.com` header to `Location: http://www.x.com` (or simply serves a malicious HTTP page that mimics the login form).
4. The victim’s browser follows the attacker‑supplied HTTP URL, never establishing TLS.
5. The user enters the username/password on the attacker‑controlled HTTP page; the credentials are transmitted in clear text and harvested.

Because the user never typed `https://`, the attacker does not need to break TLS – they only need to tamper with the **unencrypted** HTTP redirect.

---

### 3. Is there any difference?
Yes.  The **difference lies in the exposure of the initial request**:
* With an explicit `https://` URL, the TLS handshake occurs **before** any data (including the request for the login page) is transmitted, preventing the attacker from inserting or modifying traffic without triggering a certificate error.
* With an `http://` URL that relies on a server‑side redirect, the initial exchange is in clear text, giving a man‑in‑the‑middle the opportunity to perform an SSL‑stripping attack and capture credentials.

If the site employs **HTTP Strict Transport Security (HSTS)** with a preload flag, the browser would automatically upgrade any `http://` request to HTTPS, eliminating the attack surface.  In the absence of HSTS, the attacker’s SSL‑stripping attack is feasible.

---

**Conclusion:**  The security of the login page depends on how the user reaches it.  Typing `https://www.x.com` is safe (barring certificate‑related attacks), whereas starting with `http://www.x.com` opens a window for SSL‑stripping attacks unless HSTS is enforced.
