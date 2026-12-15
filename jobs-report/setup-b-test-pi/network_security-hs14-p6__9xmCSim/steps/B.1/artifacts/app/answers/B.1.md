# Certificate Pinning

## Definition
Certificate pinning is a client‑side security technique that **binds (or “pins”) a specific X.509 certificate, public‑key, or CA‑subject to a particular server identity**.  The client stores a trusted representation of that certificate (or its thumbprint, SPKI hash, etc.) and, during each TLS handshake, verifies that the certificate presented by the server exactly matches the pinned value.

## Why it is useful
- **Mitigates compromised or rogue CAs** – Even if a Certificate Authority issues a fraudulent certificate for the target domain, the client will reject it because the presented certificate does not match the pinned one.
- **Reduces exposure to mis‑issuance** – Prevents man‑in‑the‑middle attacks that rely on a legitimate‑looking certificate signed by a trusted CA.
- **Provides defense‑in‑depth** – Complements the standard PKI validation (chain of trust, revocation) with an additional, application‑specific check.

## Typical Pinning Strategies
| Pinning target | Description |
|----------------|-------------|
| **Leaf certificate** | The full certificate (or its SHA‑256 fingerprint) is stored. Any change (e.g., renewal) requires an update in the client. |
| **Public‑key (SPKI) hash** | Only the Subject Public Key Info is hashed; the server may re‑issue a new certificate as long as the same key pair is used. |
| **CA or intermediate certificate** | Pins a particular intermediate CA; useful when the leaf may rotate but must be issued by the same CA. |

## Operational considerations
1. **Pin management** – Pins must be refreshed before the pinned certificate expires; otherwise legitimate connections will fail (a “pin‑failure”).
2. **Backup pins** – Many implementations store multiple pins (primary + backup) to allow smooth key‑rollover.
3. **Scope** – Pinning is usually applied per‑host or per‑application (e.g., mobile app, browser extension) because the trust decision is local.

## Formal statement
> Let `P` be the set of acceptable public‑key hashes for a given host `h`.  During a TLS handshake the client extracts the server’s public‑key hash `h_s`.  The connection is accepted **iff** `h_s ∈ P`.  This condition is evaluated *after* the normal PKI validation, thus providing an additional, independent constraint on server authenticity.

---

*References*: RFC 7469 (Public‑Key Pinning Extension for HTTP), OWASP TLS Cheat Sheet.
