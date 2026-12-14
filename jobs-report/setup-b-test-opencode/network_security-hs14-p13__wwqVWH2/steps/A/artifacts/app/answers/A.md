# Question A: Authentication — Weak vs. Strong

## 1. Definitions

### Authentication

Authentication is the process of verifying that an entity (a user, a device, or a system) is indeed who or what it claims to be. It answers the question: *"Is this claimant genuine?"*

### Weak Authentication

**Weak authentication** relies on a **single factor** that is either *knowledge-based* (something the user knows) and is vulnerable to common attack vectors such as brute-force, dictionary attacks, credential stuffing, or network sniffing. Formally, a weak authenticator satisfies:

1. **Low entropy**: The secret space is small enough that an attacker can exhaustively search it in feasible time.
2. **Single factor**: Only one independent proof-of-identity is required.
3. **Susceptibility to replay or interception**: The credential can often be captured in transit or reused by an attacker who has observed a valid session.

### Strong Authentication

**Strong authentication** requires **at least two independent factors** from the set {something you know, something you have, something you are}, as defined by the NIST authentication framework. It additionally satisfies:

1. **High entropy**: Secrets are drawn from a sufficiently large space to make exhaustive search infeasible.
2. **Multi-factor / MFA**: The attacker would have to compromise *multiple independent* factors simultaneously — each factor presents an independent failure probability, and the joint failure probability is the product (assuming independence).
3. **Resistance to replay**: Strong mechanisms employ challenge–response, nonces, timestamps, or one-time codes so that previously observed authenticator values are useless in subsequent attempts.

### Formal Justification for "Strong"

If the probability of guessing factor $i$ is $p_i$, then for $n$ independent factors the overall probability of a successful impersonation is:

$$P_{\text{impersonation}} = \prod_{i=1}^{n} p_i$$

With two strong factors each having $p \approx 2^{-80}$, we obtain $P \approx 2^{-160}$, which is computationally infeasible. This exponential reduction in adversarial success probability is the mathematical core of what makes authentication "strong."

---

## 2. Key Differences

| Property | Weak Authentication | Strong Authentication |
|---|---|---|
| Number of factors | 1 | ≥ 2 |
| Entropy of secret | Low (e.g., human-memorable password) | High (e.g., hardware key, biometric template) |
| Replay resistance | Usually none | Challenge–response, OTPs, signed challenges |
| Susceptibility to brute-force | Yes, if entropy is low | Impractical; rate-limiting + high entropy |
| Susceptibility to credential stuffing | Yes | No (OTP / device-bound keys prevent reuse) |
| Typical threat model | Passive eavesdropper, offline dictionary attack | Active MITM, physical compromise of one factor |

---

## 3. Example of Weak Authentication

### Password-Only Authentication (e.g., a static password over HTTP)

A user authenticates to a web service by submitting a username and a plaintext (or lightly hashed) password over an unencrypted HTTP connection.

- **Single factor** ("something you know").
- **Low entropy** for typical human-chosen passwords (often $< 2^{28}$ effective bits).
- **Vulnerable to**:
  - *Offline brute-force / dictionary attack*: An attacker who obtains the password hash (from a data breach) can try billions of guesses per second on commodity hardware.
  - *Replay*: If transmitted without TLS, the password is captured by any observer on the network.
  - *Phishing*: The user is tricked into sending the password to a rogue server.

This is the textbook example of weak authentication.

---

## 4. Example of Strong Authentication

### FIDO2 / WebAuthn with a Hardware Security Key (e.g., YubiKey)

A user authenticates by possessing a hardware token that stores a private key. The authentication protocol proceeds as follows:

1. The server generates a **cryptographic challenge** (a random nonce).
2. The client (browser) sends this challenge to the hardware token.
3. The token signs the challenge with its resident private key and returns the **signature** (a one-time authenticator response).
4. The server verifies the signature using the registered public key.

This is strong authentication because it provides **two factors**:
- **Something you have**: The hardware token (the private key never leaves the device).
- **Something you are** (or know): The user must physically touch the device and/or enter a PIN on it, providing biometric or knowledge-based binding.

**Security properties**:
- **Resistance to phishing**: The signature is bound to the server's origin (RP ID). A signature created for a phishing domain will be rejected by the genuine server.
- **Replay resistance**: Each challenge is unique; a captured signature cannot be replayed.
- **No secret transmission**: The private key never traverses the network, eliminating interception risks.

---

## 5. Summary

Weak authentication relies on a single, often low-entropy factor and is vulnerable to brute-force, replay, and interception attacks. Strong authentication combines two or more independent factors with high-entropy secrets, challenge–response protocols, and resistance to phishing, thereby reducing the attacker's probability of success to a negligible level. The shift from weak to strong authentication is a foundational principle of modern network security architecture.
