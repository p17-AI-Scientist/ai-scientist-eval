# Question A: Authentication (2 points)

## Weak vs. Strong Authentication

### Definition of Authentication

Authentication is the process by which a principal (user, device, or service) proves its identity to another principal. A common formal model defines authentication as a protocol goal where two parties — a claimant $P$ and a verifier $V$ — reach mutual assurance that $P$ is who (or what) it claims to be, even in the presence of an active adversary.

### Weak Authentication

**Definition:** *Weak authentication* occurs when the protocol guarantees that the claimant had access to the correct secret at the time of authentication, **but does not** prevent an adversary from mounting offline brute-force, dictionary, or replay attacks against that secret. In the formal sense, weak authentication provides **only endpoint authentication**: both parties are assured that some party possessing the shared credential is on the other end, but no guarantees are made about session freshness, key negotiation, or protection against passive eavesdropping on derived material.

In the extended strand-catenation model of Goguen and Meseguer (or equivalently, in the Dolev-Yao framework), weak authentication satisfies the goal of **agent authentication** (the claimant $P$ is present), but **fails** the stronger goals of **freshness / key integrity**, meaning an adversary who observes the protocol run cannot necessarily derive the session keys, yet can still mount offline attacks against the underlying shared secret if it is low-entropy.

**Key characteristics:**
- The verifier confirms the claimant knows a shared secret, but the protocol may not protect against **offline password guessing**, **dictionary attacks**, or **replay attacks**.
- No mutual authentication is guaranteed (only one direction, if at all).
- No session key agreement or key integrity assurance.
- The secret is typically a low-entropy password or shared key that can be guessed if enough protocol transcripts are captured.

**Example 1 — PAP (Password Authentication Protocol):**
PAP sends a username and password in plaintext over the link. An adversary who passively observes the connection can capture the password and authenticate later. PAP provides only endpoint authentication and is vulnerable to offline brute-force attacks.

**Example 2 — MS-CHAPv1:**
MS-CHAPv1 challenges a client to hash the password using the insecure LAN Manager hash (DES-based). An attacker who captures the challenge–response pair can perform an offline dictionary attack against the weak hash. MS-CHAPv1 also does not achieve mutual authentication (the server authenticates the client, but the client cannot verify the server).

---

### Strong Authentication

**Definition:** *Strong authentication* guarantees that a party is indeed who it claims to be, typically through the use of asymmetric cryptography (public-key infrastructure), multi-factor mechanisms, or protocols that simultaneously provide freshness, mutual authentication, and secure key agreement. Formally, strong authentication satisfies:

1. **Mutual authentication** — both $P$ and $V$ are assured of each other's identity.
2. **Freshness** — each session is bound to a fresh nonce/timestamp, preventing replay attacks.
3. **Key integrity** — if session keys are derived, the protocol ensures they are known only to $P$ and $V$.
4. **Resistance to offline attacks** — the secrets involved are high-entropy (e.g., private keys, hardware tokens, biometrics), making brute-force infeasible.

In formal verification terms, strong authentication achieves the full strand-catenation property: the verifier is certain not just that $P$ participated, but that $P$ participated in the **current** session, with the **intended** partner, and that no compromise of the session keys is possible.

**Key characteristics:**
- Relies on high-entropy secrets (asymmetric key pairs, hardware tokens, multi-factor secrets).
- Typically involves nonce/challenge–response to ensure freshness.
- Provides mutual authentication and secure key exchange.
- Resistant to replay, man-in-the-middle, and offline guessing attacks.

**Example 1 — Mutual authentication and key exchange (e.g., TLS 1.3 with client certificates):**
In TLS 1.3, both server and client present X.509 certificates signed by a trusted CA. Each party proves knowledge of the corresponding private key by signing the key-share (diffie-hellman ephemeral) values. The protocol guarantees:
- Mutual authentication via digital signatures.
- Forward secrecy via ephemeral Diffie–Hellman.
- Freshness via randomized nonces and DH secrets.

**Example 2 — FIDO2/WebAuthn (Passkeys):**
WebAuthn binds the client's private key to a specific RP (relying party) ID. The authenticator signs a challenge that includes the RP ID, preventing phishing. The private key never leaves the hardware authenticator (e.g., a security key or platform authenticator). An adversary cannot derive the private key from the signature, and the use of per-RP key pairs prevents cross-site correlation. This is strong authentication because:
- The private key is high-entropy (≥256 bits).
- The signature binds to the RP ID (phishing resistance).
- A fresh challenge ensures freshness (replay resistant).
- Multi-factor binding: possession (hardware key) + presence (user interaction).

---

### Summary Comparison

| Property | Weak Authentication | Strong Authentication |
|---|---|---|
| **Basis** | Shared low-entropy secret (password) | High-entropy secret (private key, multi-factor) |
| **Authentication direction** | Often unilateral | Mutual |
| **Replay resistance** | Often absent | Ensured by nonces/timestamps |
| **Offline attack resistance** | Vulnerable | Resistant |
| **Key exchange** | Not provided | Secure key agreement (e.g., ECDH) |
| **Forward secrecy** | No | Yes (with ephemeral DH) |
| **Formal guarantee** | Agent authentication only | Agent + freshness + key integrity |

---

### Formal Distinction (Brief)

In the Goguen–Meseguer extended strand-catenation model, authentication is expressed in terms of **node traces**:

- **Weak authentication** satisfies a trace property of the form: if verifier node $v$ runs, then there exists a claimant node $p$ that ran with matching data. This guarantees that some party possessing the credential was involved.

- **Strong authentication** additionally requires that the claimant node $p$ ran **in the current session** (same session index), with the **intended** partner (same identifier), and that the protocol transcript binds **fresh** values (nonces, timestamps, ephemeral DH components), ensuring that replay or reflection attacks are infeasible.

This distinction is what separates protocols like PAP and MS-CHAPv1 from protocols like TLS 1.3, Kerberos (with timestamps), and FIDO2/WebAuthn.
