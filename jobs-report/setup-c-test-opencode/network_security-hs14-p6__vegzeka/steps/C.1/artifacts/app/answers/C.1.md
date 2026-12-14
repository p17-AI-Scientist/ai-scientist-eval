# Question C.1 — HTTP vs HTTPS and Possible Attacks

## The Difference

When a user types **`http://www.x.com`** versus **`https://www.x.com`**, there is a **critical security difference** that can be exploited by a man-in-the-middle (MITM) attacker.

## Attack: SSL Stripping (SSLstrip)

The most well-known attack that exploits the HTTP → HTTPS redirect pattern is **SSL stripping**, described by Moxie Marlinspike in 2009.

### How It Works

1. **The attacker positions themselves as a MITM** on the network (e.g., on the same public Wi-Fi, or at an intermediary router/ISP).

2. **The user types `http://www.x.com`** and sends an unencrypted HTTP request. Since this traffic is in plaintext, the attacker can see it.

3. **The attacker intercepts the request** to `http://www.x.com` and forwards it to the real server on the user's behalf, making the server believe the legitimate user initiated the request.

4. **The server responds with a redirect** (e.g., HTTP 301 or 302) to `https://www.x.com`. The attacker intercepts this response as well.

5. **The attacker replaces the redirect** with their own: instead of telling the user's browser to go to HTTPS, the attacker either:
   - **Suppresses the redirect entirely** and relays a copy of the page (or a fake login page) over HTTP,
   - Or **serves a crafted HTTP version** of the HTTPS page that has all `https://` URLs rewritten to `http://` — including the login form action.

6. **The user's browser loads the page over HTTP** and presents it as if it were a normal web page. The user sees a login form and enters their username and password — but these credentials are sent **in cleartext** to the attacker.

7. **The attacker forwards the credentials** to the real server (to avoid detection), completing a transparent MITM.

### Why This Works

- The user typed `http://` — so the browser sends the initial request unencrypted.
- The browser does not (necessarily) know in advance that the site uses HTTPS only.
- Without additional protections (HSTS, browser-level HTTPS-first), the browser has no way of detecting that the redirect was suppressed.
- Once the user is on the HTTP login page, there is no visual indication (no lock icon, no `https://`) that the connection is unencrypted.

### Why Typing `https://www.x.com` Is Safer

When the user types **`https://www.x.com`** directly:

- The TLS handshake is established **before** any application data is exchanged.
- The server's TLS certificate is verified by the browser (checking validity, chain of trust, hostname match, revocation status).
- All subsequent communication, including login credentials, is **encrypted and authenticated** via the negotiated TLS session.
- An attacker on the network can see only that the user is connecting to `www.x.com` on port 443, but **cannot read, modify, or impersonate** the traffic.

## Additional Mitigations

1. **HSTS (HTTP Strict Transport Security)**: The server can send an `Strict-Transport-Security` header telling browsers to *always* use HTTPS for future connections, even if the user types `http://`. This is the most effective practical mitigation.

2. **HTTPS-only mode / HSTS preload lists**: Browsers maintain a list of known HTTPS-only sites, forcing HTTPS before any network request is made.

3. **User education**: Encouraging users to type `https://` or look for the padlock icon.

## Summary

| | `http://www.x.com` | `https://www.x.com` |
|---|---|---|
| Initial request | Unencrypted, visible to MITM | TLS encrypted immediately |
| Redirect visibility | Attacker can see and suppress the HTTPS redirect | No redirect needed |
| SSL stripping possible? | **Yes** | **No** |
| Credentials protected? | **No** (sent in cleartext if stripped) | **Yes** (encrypted in TLS) |
