# Certificate Pinning

## Core Idea

Certificate pinning is a security technique that binds (or "pins") a server's identity to a specific certificate or public key, rather than accepting any certificate issued by any trusted Certificate Authority (CA). When a client connects to the server, it checks whether the presented certificate or public key matches the pre-installed (pinned) value. A match allows the connection to proceed; a mismatch causes the connection to be rejected.

## Motivation

In the traditional TLS model, trust is delegated to a large pool of root CAs (often hundreds). This creates several risks:

1. **CA compromise:** If an attacker gains control of any trusted CA, they can issue a fraudulent certificate for any domain and perform a man-in-the-middle (MitM) attack undetected.
2. **Mistaken issuance:** A CA may inadvertently issue a certificate for a domain it should not have.
3. **Legal coercion:** A CA may be compelled by law enforcement or other authorities to issue a certificate for a domain without the domain owner's knowledge.
4. **Malicious insider:** A rogue employee within a CA could issue fraudulent certificates.

Certificate pinning eliminates the reliance on this broad CA trust hierarchy for the specific connection, mitigating all of the above risks.

## How It Works

1. **Pinning metadata is embedded in the client** — typically shipped with the application (e.g., embedded in the app code or configuration). The pinned value can be:
   - The server's full certificate (certificate pinning), or
   - A hash of the server's public key (public-key pinning), or
   - A hash of the subject public key info (SPKI) of the certificate.

2. **On each TLS connection,** the client performs its normal certificate chain validation, and then additionally checks whether the leaf certificate's public key (or the full certificate) matches the pinned value.

3. **If the pin is valid,** the connection proceeds. If it does not match, the connection is terminated.

Formally, let $P$ be the set of pinned public-key hashes stored in the client, and let $K_{server}$ be the public key presented by the server in the TLS handshake. The client accepts the connection if and only if

$$\exists h \in P \text{ such that } h = \text{Hash}(\text{SPKI}(K_{server})),$$

where $\text{SPKI}(K)$ denotes the SubjectPublicKeyInfo encoding of key $K$, and $\text{Hash}$ is a cryptographic hash function (typically SHA-256).

## Relationship to Standard TLS

Certificate pinning is an additional layer on top of standard TLS validation. Standard TLS relies on a chain of trust rooted in pre-installed CA certificates. Pinning adds a second, independent trust anchor: the application developer's pre-selected certificate or public key. Both conditions must be satisfied for the connection to succeed.

## Practical Adoption

The most well-known adoption of certificate pinning was by Google in **HPKP (HTTP Public Key Pinning)**, which allowed a server to instruct clients (via the `Public-Key-Pins` HTTP response header) about which public keys to expect for that domain. However, HPKP was **deprecated and removed** from browsers in 2018 (Chrome 72+) because misconfiguration could permanently lock users out of a site.

Modern alternatives include:

- **App-level pinning:** Many mobile and desktop applications embed pinned certificates or public keys directly in the app code, avoiding the server-instructed deployment problem.
- **Cert-Pin / CT-based approaches:** Techniques that combine certificate transparency logs with pinning for more flexible deployment.
- **Expect-CT headers:** Require that certificates used for a domain be logged in Certificate Transparency logs, providing detection of rogue CA issuance without hard-pinning.

## Trade-offs

- **Security benefit:** Significantly reduces the attack surface from CA compromise or rogue CA issuance.
- **Operational risk:** If the pinned certificate expires or is revoked and the client has no mechanism to update the pin, legitimate users are permanently locked out.
- **Key/cert rotation:** Requires a well-planned out-of-band mechanism to update pinned values (e.g., out-of-band OTA updates for apps, or a backup pin).
