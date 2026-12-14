# TLS Web Services – Attack Scenario for HTTP vs HTTPS Entry

## Situation
- The bank forces a **redirect** from `http://www.x.com` (plain HTTP) to `https://www.x.com` (TLS).  
- A user may reach the site by **typing** either URL directly.

## Possible attack when the user types **`http://www.x.com`**
1. **Man‑in‑the‑middle on the clear‑text request** – The first request is ordinary HTTP, therefore it is **not protected by TLS**.  An attacker who can control the network path (e.g., a rogue Wi‑Fi hotspot, ISP‑level injection, or DNS spoofing) can:
   * **Intercept the request** and **suppress the legitimate redirect** to HTTPS.
   * **Serve a forged HTTP page** that mimics the bank’s login form.  Because the page is delivered over HTTP, the browser shows it as an insecure page and the user may not notice the missing padlock.
   * When the victim enters the username and password, the attacker captures the credentials in clear text.
2. This is the classic **SSL‑stripping** attack (Moxie Marlinspike, 2009).  The attacker never needs to break TLS; they simply keep the connection in clear text.

## What changes if the user types **`https://www.x.com`** directly?
- The **first packet** is already encrypted with TLS.  To succeed, the attacker must present a **valid certificate** for `www.x.com` that the client will accept.
- Without a compromised or rogue Certificate Authority (or a valid pin‑bypass), the attacker cannot trivially impersonate the site, so the SSL‑stripping technique **fails**.
- Nevertheless, the user is still exposed to **pre‑TLS attacks** such as:
  * **DNS hijacking** – the attacker can return an IP address they control.  The client then initiates a TLS handshake with the attacker’s server.  If the attacker cannot provide a trusted certificate, the browser will warn the user (which may be ignored).
  * **TLS downgrade** – if the client and server support multiple TLS versions/ciphers, a malicious network device could attempt a downgrade, but modern browsers implement strict downgrade protection.

## Summary of the difference
| Entry URL | Attack surface | Feasibility of credential theft |
|-----------|----------------|---------------------------------|
| `http://www.x.com` | Clear‑text request, redirect can be suppressed | **High** – attacker can serve a fake login page and capture credentials without breaking TLS (SSL‑stripping). |
| `https://www.x.com` | Initial TLS handshake; attacker must defeat PKI | **Low** – attacker needs a valid certificate or successful DNS hijack; SSL‑stripping is not possible. |

Thus, the **main difference** is that typing the plain‑HTTP URL exposes the user to a **network‑level MITM that can replace the redirect with a malicious page**, whereas typing the HTTPS URL forces the use of TLS from the first byte, greatly reducing the attacker’s ability to steal credentials.  The remaining risk (DNS hijack, user‑ignored warnings) is common to both but does not enable the same effortless credential‑theft attack.
