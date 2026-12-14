# Certificate Pinning

Certificate pinning is a client‑side mitigation that binds (or *pins*) a server’s expected public‑key material to the application or platform, rather than trusting any certificate issued by any CA that the operating system trusts.  The client stores a fingerprint (e.g., SHA‑256 hash) of the server’s leaf certificate, its subject public‑key, or the issuing CA’s certificate.  During each TLS handshake the client validates the presented certificate chain **and** checks that the pinned value matches the one received.  If the match fails, the connection is aborted, even if the certificate is otherwise valid and signed by a trusted CA.

**Why this improves security**
1. **Reduces the trust‑on‑first‑use surface** – an attacker who can obtain a fraudulent certificate from a compromised or overly‑permissive CA cannot impersonate the server because the pin does not match.
2. **Mitigates CA compromise or mis‑issuance** – the client’s trust is narrowed to a specific key, so the broader PKI hierarchy is bypassed for that connection.
3. **Limits downgrade attacks** – pinning forces the client to accept only the known certificate (or its legitimate successor, if a backup pin is provided), preventing an attacker from forcing the use of an older, weaker certificate chain.

**Operational considerations**
- Pins must be managed carefully; a change in the server’s certificate (e.g., renewal) requires updating the client’s pins, otherwise legitimate connections will be blocked.
- To avoid a single‑point failure, applications often embed multiple pins (primary and backup) so that a planned key rotation does not render the client unusable.

In summary, certificate pinning strengthens TLS by adding an explicit, application‑level check that the server’s public‑key fingerprint matches a pre‑known value, thereby limiting the impact of CA‑related attacks.
