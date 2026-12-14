# Question B.1: Certificate Pinning

## Idea

**Certificate pinning** (also known as **public key pinning**) is a security mechanism that restricts the set of certificates or public keys that a client (e.g., a web browser or a mobile application) will accept for a given server domain. Instead of trusting any certificate signed by any Certificate Authority (CA) in the system's trust store, the client is configured — either by the server administrator or by the application developer — to accept **only** a specific certificate, a specific public key, or a small, explicitly listed set of them.

## How It Works

During the TLS handshake, the client receives the server's certificate chain as usual. In addition to the standard PKI validation steps (expiration, signature chain to a trusted root, hostname matching, revocation checking, etc.), the client performs an extra check:

> Does the presented certificate's **public key** (or the certificate itself) match a **pre-registered pin**?

If it does, the connection proceeds. If it does not, the connection is terminated — even if the certificate is otherwise valid and signed by a trusted CA.

Pins are typically stored as hashes of the Subject Public Key Information (SPKI) block. For example, an HPKP (HTTP Public Key Pinning) header might contain:

```
Public-Key-Pins: pin-sha256="base64-encoded-spki-hash"; max-age=5184000; includeSubDomains
```

This tells the client to accept connections to the domain and all its subdomains only if the server presents a certificate whose SPKI hash matches the pinned value.

## Security Motivation

The core threat certificate pinning is designed to mitigate is **CA compromise or misissuance**. In the standard PKI model, any trusted CA can issue a valid certificate for any domain. If a CA is:

- **Compromised** by an attacker, or
- **Tricked** into issuing a fraudulent certificate, or
- **Coerced** by a government or other entity,

then an adversary can perform a passive or active man-in-the-middle (MitM) attack on any TLS connection to that domain by presenting a legitimately signed (but fraudulent) certificate.

Certificate pinning eliminates this attack vector for pinned domains, because the client will reject even a properly CA-signed certificate if its public key does not match the pinned value.

## Advantages

1. **Defense against rogue or compromised CAs** — the most significant attack surface in the traditional PKI is the trust anchor (the CA itself). Pinning narrows the trust surface to a single entity (the server's own key).
2. **Detection of unexpected certificate changes** — if a certificate is renewed or replaced, a pinned client will notice the mismatch immediately, providing an early warning signal.
3. **Stronger guarantees for high-assurance applications** — particularly relevant for mobile apps and critical infrastructure where the server operator has full control over certificate deployment.

## Disadvantages and Risks

1. **Operational fragility** — pinning requires careful management of key rollover. If the pinned key is rotated and the updated pins are not propagated (or the `max-age` window is insufficient), legitimate users are locked out.
2. **No protection against TLS-level MitM by a determined adversary with a valid cert** — pinning does not prevent MitM if the attacker can obtain a valid certificate from a CA that the client does **not** pin against (e.g., a CA not in the pinned set).
3. **Does not replace PKI** — pinning is a supplementary mechanism, not a replacement for proper CA security and certificate validation.
4. **Compatibility concerns** — pinning can interfere with load balancers, CDNs, or certificate management systems that dynamically rotate keys, unless all legitimate key variants are pinned.

## Modern Status

The HTTP Public Key Pinning (HPKP) specification was **deprecated** by major browsers (Chrome, Firefox) starting around 2018–2019 because real-world incidents of mispinning caused widespread service outages. However, the **concept** remains in use:

- **Android** supports public key pinning via its Network Security Configuration.
- **iOS/macOS** supports pinning through App Transport Security (ATS) custom trust anchors.
- **Certificate Transparency (CT)** has partially reduced the need for pinning by providing a public, auditable log of all issued certificates, enabling rapid detection of rogue CA issuance.

## Conclusion

Certificate pinning strengthens TLS security by narrowing the client's trust to a specific, pre-known server public key (or certificate), thereby mitigating the risk of MitM attacks stemming from CA compromise or misissuance. While operationally risky and less emphasized today due to the advent of Certificate Transparency, it remains a valuable defense-in-depth mechanism for applications that can manage key rollover reliably.
