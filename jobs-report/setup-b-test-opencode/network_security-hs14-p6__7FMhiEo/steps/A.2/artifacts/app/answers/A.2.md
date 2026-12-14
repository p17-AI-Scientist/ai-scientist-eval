# Question A.2: Main Differences Between RSA and DH-Based Key Exchange in TLS

## Overview

In TLS 1.2 and earlier, two primary key exchange mechanisms are used to establish the premaster secret: **RSA key transport** and **Diffie–Hellman (DH)-based key exchange** (DHE/ECDHE). They differ fundamentally in how the premaster secret is established, how it is transmitted (if at all), and what security properties they provide.

---

## 1. Method of Establishing the Premaster Secret

### RSA Key Transport

The client generates a random premaster secret $P \in \{0,1\}^{48}$ (for TLS 1.2). It encrypts $P$ under the server's **long-term RSA public key**:

$$C = \text{RSA-PublicKey}_{\text{server}}(P)$$

The ciphertext $C$ is sent to the server in the `ClientKeyExchange` message. The server decrypts it using its **long-term RSA private key** to recover $P$.

$$P = \text{RSA-PrivateKey}_{\text{server}}(C)$$

### DH-Based Key Exchange (DHE / ECDHE)

Neither party generates or transmits the premaster secret. Instead, both parties contribute **ephemeral** public values:

- The client generates ephemeral $(d_C, D_C)$ and sends $D_C$.
- The server generates ephemeral $(d_S, D_S)$ and sends $D_S$.

Each party locally computes the shared secret using the Diffie–Hellman function:

$$P = \text{DH}(d_C, D_S) = \text{DH}(d_S, D_C)$$

The premaster secret is **never transmitted over the wire**.

---

## 2. Role of the Server's Long-Term Key

### RSA

The long-term RSA key is used for **both authentication and key transport**. Decrypting the premaster secret requires $K_{\text{RSA}}$. Compromise of $K_{\text{RSA}}$ directly compromises all sessions whose ciphertexts were recorded.

### DH-Based (DHE / ECDHE)

The long-term key (RSA or ECDSA) is used **only for authentication**, by signing the ephemeral DH parameters:

$$\sigma_S = \text{Sign}_{K_{\text{long}}}(D_S \parallel \text{Handshake Messages})$$

The key exchange itself does not involve $K_{\text{long}}$ at all. This **decouples authentication from key agreement**.

---

## 3. Forward Secrecy

### RSA — No Perfect Forward Secrecy

If the server's long-term RSA private key is compromised at any point, an adversary who has recorded the TLS handshake can retroactively decrypt $C$ and recover $P$ for **any past session**. This is the defining weakness of RSA key transport.

### DH-Based — Perfect Forward Secrecy (PFS)

Each session uses a fresh ephemeral key pair. After the session ends, $d_C$ and $d_S$ are securely erased. Even if $K_{\text{long}}$ is later compromised, the adversary cannot recompute $P$ for any past session because they lack the ephemeral private keys and cannot solve the DH problem. This is the defining advantage of DH-based key exchange.

---

## 4. Computational Cost

### RSA

The client performs one RSA encryption (modular exponentiation with a small public exponent, e.g., $e = 65537$), which is very fast. The server performs one RSA decryption (modular exponentiation with a large private exponent), which is more expensive but done infrequently.

### DH-Based

Both parties must perform a full modular exponentiation (for DHE) or elliptic curve scalar multiplication (for ECDHE) in every handshake. ECDHE is notably more efficient than DHE and can be comparable to or faster than RSA in practice, especially on modern hardware. DHE requires larger key sizes (2048+ bits) for equivalent security.

---

## 5. Vulnerability to Passive Recording Attacks

### RSA

Vulnerable to **harvest-now, decrypt-later** attacks. An adversary need only record the handshake transcript; once the long-term key is obtained (however long after the session), all recorded sessions are compromised.

### DH-Based (PFS-enabled)

Immune to harvest-now, decrypt-later attacks. Recorded handshakes remain secure indefinitely, as long as the computational hardness of the DH problem holds.

---

## Summary Table

| Property | RSA Key Transport | DH-Based (DHE/ECDHE) |
|---|---|---|
| Premaster secret transmission | Encrypted, sent over the wire | Never transmitted; computed locally |
| Long-term key role | Authentication + key transport | Authentication only (signature) |
| Perfect forward secrecy | No | Yes |
| Ephemeral keys | No | Yes (per session) |
| Computational cost (client) | Low (small-exponent RSA) | Moderate (DH/EC DH) |
| Harvest-now, decrypt-later | Vulnerable | Immune |

---

## Conclusion

The fundamental difference is that **RSA key transport binds the server's long-term private key to both authentication and key exchange**, making the premaster secret recoverable from recorded traffic upon long-term key compromise. **DH-based key exchange decouples these concerns** by using ephemeral keys for key agreement and reserving the long-term key for authentication alone, thereby achieving perfect forward secrecy at the cost of slightly higher per-session computational overhead.