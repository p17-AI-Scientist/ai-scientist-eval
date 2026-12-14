# Question A: Authentication — Weak vs. Strong Authentication (2 points)

## 1. Definitions

### 1.1 Authentication

Authentication is the process by which a system verifies that an entity (user, device, or service) is who or what it claims to be. This is distinct from *authorization*, which determines what an authenticated entity is permitted to do.

### 1.2 Authentication Factors

Authentication relies on one or more of the following **factors**:

| Factor | Description | Examples |
|---|---|---|
| **Knowledge** (something you *know*) | A secret known only to the user | Password, PIN, passphrase |
| **Possession** (something you *have*) | A physical object the user possesses | Smart card, hardware token (e.g., YubiKey), smartphone receiving an OTP |
| **Inherence** (something you *are*) | A biometric trait inherent to the user | Fingerprint, iris/retina scan, facial geometry |
| **Location / Context** (something about your *context*) | Where or when the authentication occurs | Geofence, IP address range, time of day |

---

## 2. Weak Authentication

### 2.1 Definition

**Weak authentication** is authentication that relies on a **single factor** — typically the *knowledge* factor (e.g., a password or PIN) — **without** any compensating controls such as rate limiting, account lockout, or multi-factor enforcement. It is inherently more vulnerable to a broad range of attacks because compromising a single credential is sufficient to fully authenticate.

### 2.2 Key Characteristics

1. **Single factor** — Only one authentication factor is used.
2. **Low assurance** — The probability of a successful impersonation attack is relatively high.
3. **Single point of failure** — If the single credential is compromised, the attacker gains full access.
4. **Susceptibility to common attacks** — Including:
   - *Brute-force* and *dictionary attacks* (repeated guessing).
   - *Credential stuffing* (using leaked credentials from other services).
   - *Phishing* (tricking the user into revealing the secret).
   - *Replay attacks* (if the credential is transmitted in cleartext).
   - *Keylogging / man-in-the-middle* (passive interception).
   - *Password reuse* (users reuse the same password across systems).

### 2.3 Example

**Example: A web application that authenticates users solely with a static password.**

- The user provides a username and a plaintext (or even hashed but transmitted via HTTPS-only) password.
- If the password is "Password123" or a dictionary word, a brute-force or dictionary attack can guess it.
- If the password is stored improperly (e.g., in plaintext or with a weak hash like MD5 without salt), a database breach immediately yields all credentials.
- An attacker who intercepts the credential in transit (via man-in-the-middle, a compromised router, or unencrypted Wi-Fi) can replay it to gain access.

This is **weak** because the attacker needs to compromise **only one thing** — the password — and the system provides no additional layer of defense.

---

## 3. Strong Authentication

### 3.1 Definition

**Strong authentication** requires the use of **multiple independent factors** (multi-factor authentication, MFA), ensuring that compromising one factor is insufficient for impersonation. Strong authentication provides a significantly higher level of assurance because an attacker would need to simultaneously compromise two or more distinct categories of evidence.

### 3.2 Key Characteristics

1. **Multi-factor** — At least two factors from different categories (knowledge + possession, or possession + inherence, etc.) are required. The factors must be *independent*: compromising one must not trivially compromise the others.
2. **High assurance** — The probability of a successful impersonation attack is very low.
3. **Defense in depth** — Compromise of a single factor does not lead to full access.
4. **Resistant to a broad range of attacks** — Even if a password is stolen (phishing, keylogging, data breach), the attacker still lacks the second factor (e.g., a physical token or biometric).

### 3.3 Example

**Example: Two-Factor Authentication (2FA) using a password + hardware token (TOTP).**

- The user must provide:
  1. **Something they know**: a password (knowledge factor).
  2. **Something they have**: a hardware token or smartphone app generating a time-based one-time password (TOTP, possession factor).
- Even if an attacker phishes the user's password, they cannot authenticate without also possessing the user's device or token.
- Even if an attacker steals the user's token (e.g., a stolen phone), they still need the password.
- TOTP credentials are short-lived (typically valid for 30 seconds), mitigating replay attacks.

This is **strong** because the attacker must compromise **two independent factors**, which is significantly harder than compromising a single password. The failure modes of the two factors are largely independent, providing genuine defense-in-depth.

---

## 4. Comparative Summary

| Property | Weak Authentication | Strong Authentication |
|---|---|---|
| **Number of factors** | Single factor | Two or more independent factors |
| **Assurance level** | Low | High |
| **Compromise consequence** | Full unauthorized access with one credential | No access unless ≥2 factors are compromised |
| **Resistance to brute-force / phishing** | Poor | Significantly better |
| **Resistance to credential stuffing** | Poor | Good (stolen password alone is insufficient) |
| **User convenience** | Higher (fewer steps) | Lower (more steps, though passkeys/WebAuthn can improve UX) |
| **Cost / complexity** | Low | Higher |

---

## 5. Formal Reasoning

The fundamental reason strong authentication is more secure than weak authentication can be formalized probabilistically. Let:

- $P_{\text{weak}}$ be the probability of successfully impersonating a user under weak authentication.
- $P_{\text{strong}}$ be the probability under strong authentication with $n$ independent factors.

If each factor $i$ has an individual compromise probability $p_i$, and the factors are **independent** (the compromise of one does not affect the probability of compromising another), then:

$$P_{\text{strong}} = \prod_{i=1}^{n} p_i$$

Since each $p_i \ll 1$, the product is exponentially smaller than any individual $p_i$. In contrast:

$$P_{\text{weak}} = p_k$$

for the single knowledge factor $k$. Hence:

$$P_{\text{strong}} \ll P_{\text{weak}}$$

This demonstrates that strong authentication with independent multi-factor requirements provides provably higher security than weak authentication relying on a single factor.

---

*In summary, weak authentication relies on a single factor (typically a password), making it vulnerable to a wide range of attacks that require compromising only one piece of evidence. Strong authentication requires multiple independent factors, dramatically reducing the probability of successful impersonation and providing defense-in-depth.*
