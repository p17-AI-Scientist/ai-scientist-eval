# Answer B – Strengthening SSH Against Password‑Cracking Attacks

**Question:** List two strategies that increase SSH’s resistance to password‑cracking attacks.  Provide rigorous reasoning for each.

---

## 1. Enforce Strong, High‑Entropy Password Policies (and optionally rate‑limit login attempts)

### Reasoning
* **Password entropy** directly determines the size of the search space for an offline or online brute‑force attacker.  By requiring passwords of at least *N* characters drawn from a large character set (e.g., 12 characters including upper‑case, lower‑case, digits, and symbols), the entropy can be made ≥ 80 bits.  With 80 bits, a modern GPU cluster would need on the order of 2⁸⁰ ≈ 1.2 × 10²⁴ guesses, which is computationally infeasible.
* **Complexity rules** (no dictionary words, no reuse of previous passwords) prevent attackers from applying efficient word‑list or hybrid attacks that dramatically reduce the effective search space.
* **Account lockout or login‑rate limiting** (e.g., `MaxAuthTries`, `LoginGraceTime`, `pam_tally2`) mitigates the *online* component: even if a password has modest entropy, an attacker can only submit a limited number of guesses per connection before the session is terminated or the account is temporarily disabled.  This forces the attacker to perform a *slow* offline dictionary attack on captured traffic (which is hard because SSH encrypts the authentication exchange), further reducing practicality.

Together, high‑entropy passwords and rate‑limiting raise both the *cost per guess* and the *number of guesses* an attacker can feasibly make, thwarting most practical password‑cracking attempts.

---

## 2. Deploy Public‑Key Authentication (and disable password authentication)

### Reasoning
* **Public‑key authentication** replaces the password‑based challenge‑response with a cryptographic proof of possession of the private key.  The server never receives a secret that can be guessed; instead the client signs a server‑generated nonce with its private key.  An attacker who intercepts the SSH traffic obtains only the signed data, which cannot be reused to authenticate because the nonce changes for every session.
* If password authentication is *disabled* (`PasswordAuthentication no` in `sshd_config`), the only viable login method is the key‑based one, eliminating the attack surface for password‑cracking entirely.  Even if an attacker obtains a password‑hash from another source, it is irrelevant because SSH will ignore it.
* **Additional hardening** – requiring *encrypted* private keys protected by a strong passphrase, and using hardware tokens (e.g., YubiKey, smart cards) that store the private key, adds a second factor.  Even if the passphrase is weak, the hardware token can enforce rate‑limited signing attempts, limiting offline brute‑force on the private key.

By moving authentication to a public‑key scheme and disabling password logins, the system removes the password‑cracking vector altogether, providing the strongest practical resistance against such attacks.

---

## Summary
1. **Enforce strong, high‑entropy passwords** together with login‑rate limiting to make online brute‑force impractical.
2. **Adopt public‑key authentication and disable password authentication**, eliminating the password‑cracking vector and optionally adding hardware‑backed second‑factor protection.

Both strategies raise the attacker's effort dramatically and are widely recommended in hardening guidelines for SSH.
