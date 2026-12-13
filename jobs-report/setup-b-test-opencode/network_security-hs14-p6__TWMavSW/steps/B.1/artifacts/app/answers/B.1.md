# Question B.1 — Certificate Pinning

## Idea

Certificate pinning is a security mechanism that **restricts the set of Certificate Authorities (CAs)** or **specific public keys/certificates** that a client will accept when establishing a TLS connection. Instead of trusting any certificate issued by any CA in the system's trusted CA store, the client is configured in advance to accept only a specific certificate, a specific public key, or a limited set of trusted CAs for a given server or domain.

## How It Works

In the standard TLS model, a client trusts any certificate that is:
1. Signed by any CA in its **trusted root store** (hundreds of CAs shipped by OS/browser vendors), and
2. Validly chains to a trusted root for the requested domain.

Certificate pinning tightens this by adding one of the following constraints:

### Public Key Pinning
The client stores the **hash of the server's public key** (or of the entire certificate). During the TLS handshake, the client computes the hash of the presented certificate's public key and checks it against the pinned value. The connection is accepted only if there is a match.

```
pinned_hash = SHA-256(public_key_bytes)
```

### CA Pinning
The client restricts acceptance to certificates issued by a **specific, predefined CA** (or a small whitelist of CAs), regardless of what CAs exist in the system trust store.

## Motivation

The motivation for certificate pinning is to **mitigate the risk of malicious or erroneously issued certificates** by any CA:

- **CA compromise:** If an attacker compromises a trusted CA (or gains access to a CA's intermediate signing key), they could issue fraudulent certificates for any domain. Pinning limits the damage because the attacker's certificate would not match the pinned key.
- **CA misissuance:** A CA might accidentally issue a certificate to an unauthorized party. Pinning prevents such a certificate from being accepted.
- **Government or legal coercion:** A CA might be compelled by a government to issue a certificate for a domain. Pinning makes such covert interception detectable.

## Limitations and Drawbacks

1. **Key/cert rotation is difficult:** When a server's certificate expires or is replaced, pinned clients must be updated. Out-of-date clients will fail to connect.
2. **No built-in revocation:** Unlike CRLs or OCSP, pinning does not support real-time revocation.
3. **Usability risk:** If pinned keys are rotated improperly, legitimate users are locked out.
4. **Client diversity:** A server cannot enforce pinning — it is a client-side mechanism, so only pinning-aware clients benefit.

## Modern Evolution: HPKP and Its Deprecation

- **HTTP Public Key Pinning (HPKP, RFC 7469)** allowed servers to advertise pins via the `Public-Key-Pins` HTTP header. However, HPKP was **deprecated and removed** (in Chrome 2018) because misconfiguration caused widespread lockouts, and the security benefits were deemed marginal.
- **Modern alternatives:** Today, mechanisms like **Certificate Transparency (CT)** — where all issued certificates must be publicly logged and auditable — and **Expect-CT** headers provide more practical protection against CA misissuance without the rigidity of pinning.

## Summary Statement

> Certificate pinning reduces the trust surface of TLS by replacing the broad trust in all system CAs with a narrow trust in specific certificates, public keys, or a limited set of CAs. This mitigates the risk that a compromised or misbehaving CA could enable man-in-the-middle attacks, at the cost of operational complexity in key management and the potential for user lockout during legitimate key rotations.
