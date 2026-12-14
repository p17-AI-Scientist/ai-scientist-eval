# Question A: Authentication (2 points)

## Difference between weak and strong authentication

**Authentication** is the process by which a system verifies the identity of a user (or device) that claims to be a particular entity.  The *strength* of an authentication mechanism is determined by how difficult it is for an attacker to impersonate the legitimate claimant while *maintaining usability* for the genuine user.

| Aspect | Weak Authentication | Strong Authentication |
|--------|-------------------|-----------------------|
| **Secret size / entropy** | Small secret (e.g., 4‑digit PIN, short password) → low entropy, easily guessed or brute‑forced. | Large secret (e.g., long random password, cryptographic key) → high entropy, infeasible to guess by exhaustive search. |
| **Factors used** | Typically relies on a single factor, most often *something you know* (knowledge factor) such as a password or PIN. | May combine **multiple factors** (multi‑factor authentication, MFA) – something you know, something you have (e.g., token, smart‑card, OTP), and/or something you are (biometrics). |
| **Resistance to replay / man‑in‑the‑middle** | Often vulnerable because the secret is transmitted or stored in a reversible form (plain‑text, unsalted hash). | Employs challenge‑response, cryptographic signatures, nonces, or one‑time values, making replay attacks impractical. |
| **Implementation quality** | May omit critical security controls: no account lockout, no rate limiting, no protected storage, no secure channels (e.g., HTTP). | Uses secure protocols (TLS, SSH, Kerberos), protects secrets with salted hashing or hardware security modules (HSM), enforces lockout/ throttling, and audits authentication events. |
| **Attacker effort** | Low – can be broken with simple dictionary attacks, credential stuffing, or social engineering. | High – requires solving a cryptographic challenge, stealing a hardware token, or spoofing a biometric, which is computationally or practically expensive. |

In summary, **weak authentication** provides only minimal assurance of identity and is easily bypassed, while **strong authentication** provides a high level of assurance through larger secrets, multiple factors, and robust cryptographic protocols.

## Examples

### Weak authentication example
- **4‑digit PIN for a mobile device**
  - Secret space: 10⁴ = 10,000 possibilities → ≈ 13.3 bits of entropy.
  - Typically entered over an insecure UI that may be observed (shoulder‑surfing) and may be sent to the device in clear text. 
  - An attacker can brute‑force the PIN offline or online with a few thousand attempts, especially if the device does not enforce lockout after failed attempts. 
  - No second factor is involved; possession of the PIN alone suffices to gain access.

### Strong authentication example
- **FIDO2/WebAuthn public‑key cryptography with a hardware security key**
  - The user possesses a private key stored in a tamper‑resistant authenticator (e.g., YubiKey). The public key is registered with the service.
  - During login, the server sends a *challenge* (a random nonce). The authenticator signs the challenge with the private key, producing a signature that is verified using the stored public key.
  - The operation requires both *something you have* (the hardware token) and *something you know* (a PIN or biometric to unlock the token), constituting multi‑factor authentication.
  - Because the private key never leaves the authenticator and the challenge is unique per session, replay attacks are impossible. Brute‑forcing the secret would require breaking a 256‑bit elliptic‑curve key, which is computationally infeasible.

---

**Conclusion:** Weak authentication relies on low‑entropy, single‑factor secrets that can be readily guessed or stolen. Strong authentication uses high‑entropy secrets, multiple independent factors, and cryptographic protocols that render impersonation impractical, thereby providing a much higher assurance of the claimed identity.
