# Answer to Question C.1: Attacks on HTTP vs. HTTPS for Bank x.com

## Difference Between Typing `http://www.x.com` and `https://www.x.com`

Yes, there is a **critical difference**. Typing `http://www.x.com` exposes the user to network-level attacks during the unencrypted initial connection and redirect phase, while typing `https://www.x.com` establishes a TLS-encrypted session from the outset, providing confidentiality, integrity, and server authentication.

---

## Attacks on `http://www.x.com` (HTTP → Redirect → HTTPS)

When the user types `http://www.x.com`, the initial connection is unencrypted. The bank's server responds with a redirect (e.g., HTTP 301/302) to `https://www.x.com`. Several attacks are possible during this unencrypted phase:

### 1. Man-in-the-Middle (MitM) Attack on the Redirect

An attacker on the network path (e.g., a rogue Wi-Fi access point, compromised router) can intercept the plaintext HTTP request and respond with a **fake page** instead of a legitimate redirect. For example:

- The attacker serves a **phishing page** that mimics the bank's login page but transmits credentials in cleartext to the attacker's server.
- The attacker may **strip the redirect entirely** and serve a page with no login form, denying service.

Since the initial connection is HTTP (plaintext), the client has **no way to verify** that the response actually came from the real bank server.

### 2. SSL Stripping (SSL Strip)

This is a classic MitM technique (introduced by George Horng and M. Scott Hale):

1. The user types `http://www.x.com` or clicks an HTTP link.
2. The attacker intercepts the request and forwards it to the real server.
3. The attacker establishes a normal HTTPS connection with the real server.
4. The attacker **modifies the response** — for example, rewriting all `<a href="https://...">` and `<form action="https://...">` tags to use `http://` instead.
5. The user's browser follows these modified links/forms over HTTP, sending credentials in cleartext back to the attacker.

Even though the bank *would* redirect, the attacker intercepts and modifies the redirect response before the user's browser sees it. The user may not notice because the phishing page looks identical.

### 3. DNS Spoofing / DNS Rebinding

If the DNS resolution for `www.x.com` is not protected (e.g., no DNSSEC), an attacker can:

- **Spoof the DNS response**, pointing `www.x.com` to the attacker's IP address.
- Serve a **fake phishing website** over HTTP that collects usernames and passwords.

The user typing `http://www.x.com` has no TLS connection to verify — they cannot detect that they are connected to a fake server.

### 4. HTTP Header Manipulation / Session Hijacking

If the bank sets cookies on the HTTP page (even before redirect), and those cookies lack the `Secure` flag, an attacker can:

- Intercept the cookies sent over HTTP.
- Use them to hijack the user's session.

Additionally, the attacker can inject malicious HTTP headers (e.g., `Set-Cookie`, `Content-Security-Policy`) on the response before the redirect.

### 5. Password Disclosure on the First HTTPS Request (Browser History / Referrer Leakage)

If the user previously visited `http://www.x.com`, the browser may log the URL. If the browser then navigates to `https://www.x.com`, a **referrer header** from a previous page could leak information to third parties. While not a direct credential theft, it leaks browsing habits.

---

## Attacks on `https://www.x.com` (Direct TLS Connection)

When the user types `https://www.x.com`, a TLS handshake is initiated immediately. The main attack vectors are:

### 1. Fake / Forged TLS Certificate (if the user ignores warnings)

An attacker could intercept the connection and present a **self-signed or fraudulent certificate**. If the user ignores the browser's certificate warning and proceeds anyway, their credentials are sent to the attacker. This is the **most significant residual risk** of HTTPS.

### 2. CA Compromise

If a trusted Certificate Authority is compromised, an attacker could obtain a **valid certificate** for `www.x.com` signed by that CA. In this case, the browser would trust the certificate, and the attacker could perform a **fully transparent MitM** — decrypting, inspecting, and re-encrypting all traffic.

### 3. TLS Downgrade Attack

If the server supports older, vulnerable TLS protocol versions (e.g., TLS 1.0 with weak ciphers), an attacker could force a connection to use a weaker version, enabling attacks like **BEAST** or **POODLE** to recover encrypted data.

### 4. Compromised Server Private Key

If the bank's private key is compromised, an attacker can decrypt past captured TLS sessions (if no PFS) or impersonate the server for future sessions.

---

## Comparison Summary

| Attack | `http://www.x.com` | `https://www.x.com` |
|---|---|---|
| **Network eavesdropping** | ✅ Full cleartext exposure | ❌ Encrypted |
| **MitM on redirect** | ✅ Attacker replaces redirect with phishing | ❌ Not applicable (no redirect) |
| **SSL Strip** | ✅ Possible | ❌ Impossible (no HTTP phase) |
| **DNS spoofing** | ✅ Fake server accepted | ⚠️ Mitigated by TLS cert validation |
| **Forged certificate** | N/A (no TLS) | ⚠️ Only if user ignores warnings |
| **CA compromise** | N/A | ⚠️ Possible but rare |

---

## Conclusion

Typing `http://www.x.com` is **significantly more vulnerable** because the initial unencrypted connection and redirect phase expose the user to MitM attacks (SSL stripping, fake redirects, DNS spoofing), all of which can steal credentials before the user ever reaches the TLS-protected login page. Typing `https://www.x.com` eliminates these attacks by establishing TLS from the start, providing encryption, integrity, and server authentication — with the caveat that users must still validate certificate warnings to guard against forged certificates.
