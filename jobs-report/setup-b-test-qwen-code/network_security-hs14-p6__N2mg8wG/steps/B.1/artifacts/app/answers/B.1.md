# TLS – Certificate Pinning

**Concept**

Certificate pinning is a client‑side security technique that restricts which X.509 certificates (or certificate authorities) a client will accept for a given server identity.  Instead of trusting any certificate that chains to a root CA present in the operating‑system or browser store, the client *pins* a specific certificate (or a set of acceptable public‑key hashes, SPKI hashes, or CA certificates) to the server’s hostname.  During the TLS handshake the client validates the presented certificate against the pinned value; if the match fails, the connection is aborted.

---
## Why pinning is introduced

1. **Mitigate CA compromise or mis‑issuance** – The public‑key infrastructure (PKI) relies on many trusted root CAs.  If a CA is compromised and issues a fraudulent certificate for the target domain, a normal TLS client would accept it.  Pinning eliminates this vector because the client will only accept the pre‑approved certificate, regardless of the CA that signed it.
2. **Prevent man‑in‑the‑middle (MitM) attacks using rogue certificates** – An attacker who can obtain a valid certificate from a compromised or rogue CA cannot succeed if the client expects a different certificate fingerprint.
3. **Reduce reliance on the global trust store** – Especially useful for mobile or embedded applications that embed their own trusted set rather than the system‑wide store.

---
## How it works in practice

1. **Establish the pin** – The developer embeds, at build time, one of the following:
   - The exact DER‑encoded leaf certificate.
   - The SHA‑256 hash of the leaf certificate’s public‑key (SPKI hash).
   - The hash of a trusted intermediate or root certificate.
2. **During TLS handshake**
   - The server sends its certificate chain.
   - The client extracts the relevant certificate (or public key) from the chain.
   - The client computes the same hash and compares it with the stored pin.
3. **Decision**
   - If the computed hash matches any stored pin, the handshake proceeds and the encrypted session is established.
   - If there is no match, the client aborts the connection and raises an error (e.g., *certificate pinning failure*).

---
## Security properties and limitations

- **Forward secrecy is unaffected** – Pinning does not change how session keys are derived; it only adds an additional certificate validation step.
- **Key rotation risk** – Because pins are static, legitimate certificate renewal requires updating the pinned value in the client (via an app update or a secure pin‑update mechanism).  Failure to do so results in denial‑of‑service.
- **Scope of pins** – Over‑pinning (e.g., pinning a single leaf certificate) provides strong protection but is brittle; pinning a CA or intermediate offers a balance between security and maintainability.
- **Compatibility** – Pinning is typically implemented in application code (e.g., HTTP libraries, mobile SDKs) rather than by the TLS protocol itself, so it must be deliberately added by developers.

---
## Summary

Certificate pinning strengthens TLS authentication by binding a specific certificate (or its public‑key hash) to a server’s hostname on the client side.  The client rejects any certificate that does not match the pinned value, thereby defending against attacks that exploit compromised or rogue CAs while preserving the confidentiality guarantees of TLS.
