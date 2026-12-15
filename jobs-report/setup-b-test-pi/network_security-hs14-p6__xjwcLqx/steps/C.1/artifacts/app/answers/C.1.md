# Question C.1: Attacking `http://www.x.com` vs `https://www.x.com`

## Scenario

The bank uses an HTTP-to-HTTPS redirect: when a user types `http://www.x.com`, the server responds with a `302 Found` redirect to `https://www.x.com`, where the login form is served over TLS.

## Attack: Man-in-the-Middle (MITM) on the HTTP Request

When a user types **`http://www.x.com`**, the entire initial HTTP exchange — including the request and the redirect response — is transmitted in **cleartext**. This opens the door to several attacks:

### 1. Redirect Manipulation

An active attacker on the network path (e.g., on public Wi‑Fi, a compromised router, or via BGP hijack) can intercept the `302` redirect response and **replace the `Location` header** with a URL pointing to a malicious phishing site:

```
HTTP/1.1 302 Found
Location: http://evil-attacker.com/fake-bank-portal
```

The user, trusting the redirect, is sent to a site that mimics the bank's login page but serves over plaintext HTTP (or a different TLS certificate), and their credentials are stolen.

### 2. Traffic Interception and Profiling

Even if the attacker cannot forge a convincing phishing site, they can observe:

- **That the user is accessing the bank** — the username/password are not yet sent, but the mere knowledge that the user is logging in is sensitive.
- **Timing information** — when the user connects, how long they spend on the page, etc.
- **Network metadata** — IP addresses, DNS queries, and user-agent strings.

An attacker can combine this with later HTTPS observation (e.g., via traffic analysis) to correlate the user's browsing habits with banking activity.

### 3. Early Session Hijack

The attacker could attempt to inject a tracking cookie or other state into the HTTP response before the redirect, which might persist when the user reaches the HTTPS page (if cookies are not flagged with `Secure` and `HttpOnly`).

## Contrast with `https://www.x.com`

When the user types **`https://www.x.com`** directly:

- The **TLS handshake** establishes an encrypted and authenticated channel from the very first byte.
- The server's certificate is validated by the client against its trusted CA store. A man-in-the-middle would need to present a **valid certificate** for `www.x.com`, which is infeasible without compromising the CA infrastructure or the server's private key.
- All subsequent HTTP traffic (including the login credentials) is **confidentially encrypted** and **integrity-protected**.
- An attacker cannot see, modify, or redirect any part of the session.

## Summary of Differences

| Attack vector | `http://www.x.com` | `https://www.x.com` |
|---|---|---|
| Interception of initial request | ✅ Possible | ❌ Encrypted |
| Modification of redirect | ✅ Possible | ❌ N/A (no redirect needed) |
| Credential theft | ✅ Possible (on phishing site) | ❌ Encrypted in transit |
| Traffic profiling | ✅ Possible | ❌ Obscured (SNI may leak SNI, but content is hidden) |
| MITM with forged cert | ✅ N/A (no TLS) | ❌ Detected by cert validation |

## Conclusion

The critical difference is that **HTTP provides no encryption or authentication**, allowing any intermediate network observer to intercept, modify, or redirect the initial request. The redirect-based approach (HTTP → HTTPS) is vulnerable during the brief window of the unencrypted HTTP exchange. A more robust defense includes **HSTS** (HTTP Strict Transport Security), which instructs the browser to always use HTTPS for the domain, eliminating the need for the HTTP-to-HTTPS redirect entirely.
