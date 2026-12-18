# Question A: Authentication — Weak vs. Strong

## 1. Definitions

**Authentication** is the process of verifying that a claimed identity is genuine.

### Weak Authentication

Weak authentication relies on a single factor that is either **static** (does not change per session) and/or **easily guessable, recoverable, or interceptable**. The core weakness is that compromise of the single credential permanently breaks the entire authentication mechanism — an adversary who obtains or predicts the credential can impersonate the user indefinitely.

Formally, weak authentication uses only **one of the three authentication factors**:

- **Something you know** (password, PIN)
- **Something you have** (a static token, a smart card used alone)
- **Something you are** (a biometric used alone)

The vulnerability is **single-point-of-failure**: if the factor is cracked, phished, replayed, or brute-forced, the system is fully compromised with no additional hurdle.

### Strong Authentication

Strong authentication (also called **multi-factor authentication**, MFA, or **two-factor authentication**, 2FA) requires **at least two distinct factors** from different categories. The factors must be cryptographically and operationally independent so that compromising one does not compromise the other.

Formally, strong authentication satisfies:

$$\text{authentication} = F_1 \times F_2 \times \dots \times F_k, \quad k \geq 2, \quad F_i \in \{\text{know, have, are}\}$$

The adversary must simultaneously compromise **all** required factors, which increases the effort multiplicatively rather than additively.

## 2. Key Differences

| Dimension | Weak Authentication | Strong Authentication |
|---|---|---|
| **Number of factors** | Single factor | ≥ 2 distinct factors |
| **Compromise resilience** | One break = full impersonation | Must break *all* factors simultaneously |
| **Effort for adversary** | Additive (one attack surface) | Multiplicative (independent attack surfaces) |
| **Replay/intercept protection** | Often absent | Present (e.g., dynamic tokens expire) |
| **Dependency on secrecy alone** | Yes | No (combines knowledge + possession) |

## 3. Concrete Examples

### Example of Weak Authentication: Single Static Password

A user authenticates to an email account by entering only a password (e.g., `myp@ssw0rd`).

**Why it is weak:**

1. **Brute-force vulnerability:** With modern GPU clusters, bcrypt/scrypt-hashed passwords with entropy $< 60$ bits are crackable in hours to minutes.
2. **Phishing susceptibility:** An attacker on a fake login page can obtain the password outright.
3. **Replay/intercept risk:** If transmitted over a non-TLS channel, the password is captured in cleartext.
4. **Permanent compromise:** Once obtained, the password remains valid indefinitely (until the user changes it), giving the adversary persistent access.

The entire security budget rests on the secrecy of one string, and its lifetime entropy is limited by user memory and typing conventions.

### Example of Strong Authentication: Password + Hardware Security Key (FIDO2/WebAuthn)

A user authenticates by first entering a password (**something you know**) and then pressing a FIDO2 security key (e.g., YubiKey) that performs an asymmetric cryptographic signature (**something you have**).

**Why it is strong:**

1. **Cryptographic binding to the RP (relying party):** The FIDO2 protocol signs a challenge with a device-bound private key, and the signature is bound to the origin (RP ID). An attacker on a phishing site cannot produce a valid signature for the legitimate RP.
2. **Per-authentication entropy:** Each authentication uses a fresh server-generated nonce, defeating replay attacks entirely.
3. **Independent compromise requirements:** An attacker who steals the password still cannot authenticate without physical possession of the key. Conversely, stealing the key yields nothing without the password.
4. **Resistance to brute-force:** The password factor is protected by server-side rate-limiting and key derivation; the key factor is protected by TPM-bound key storage and requires physical presence + optionally a user PIN on the device.

The security now depends on **both** a secret and a physical device, with each factor contributing independent entropy and protection.

## 4. Formal Justification

Let $E_w$ be the expected effort for an adversary to break a weak scheme and $E_s$ for a strong scheme with two factors. If the individual factor-breaking efforts are $E_1$ and $E_2$, then:

- **Weak:** $E_w = \min(E_1)$ — one factor to break.
- **Strong:** $E_s = E_1 + E_2$ — both factors must be broken (assuming independent factors).

Since $E_1, E_2 > 0$, we have $E_s > E_w$. The adversarial effort scales **additively** with each additional factor, while the defender's cost to deploy is roughly linear. This is the fundamental rationale for strong authentication.

In cryptographic terms, strong authentication raises the **security parameter** from $\lambda$ (single factor) to $\lambda_1 + \lambda_2$ (two factors, where $\lambda_i$ is the entropy of factor $i$), making exhaustive search infeasible for practical $\lambda_i \geq 60$ bits.

## 5. Summary

Weak authentication is any scheme based on a **single factor** that, once compromised, completely destroys the authentication guarantee. Strong authentication requires **multiple independent factors** so that an adversary must breach all of them simultaneously, increasing the adversarial effort multiplicatively and providing defense-in-depth against diverse attack vectors (phishing, brute-force, interception, physical theft).
