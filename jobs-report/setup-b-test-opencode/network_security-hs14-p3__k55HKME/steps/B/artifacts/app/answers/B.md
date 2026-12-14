# Answer B

**Two strategies to increase SSH’s resistance to password‑cracking attacks**

---

## 1. Enforce strong, high‑entropy passwords and use account lockout / rate‑limiting mechanisms

- **Rationale:**  Password‑cracking attacks (online brute‑force or dictionary attacks) succeed most quickly when users choose short or predictable passwords.  By requiring passwords that are long (≥12–16 characters), contain a mix of uppercase, lowercase, digits, and symbols, and are not based on dictionary words, the effective search space for an attacker grows exponentially (≈95ⁿ possibilities for n characters from the full printable ASCII set).  This makes exhaustive online guessing infeasible within practical time limits.
- **Implementation details:**
  * Configure `PasswordAuthentication` to be **yes** only for accounts that meet a password‑complexity policy (e.g., via PAM `pam_pwquality` or `pam_cracklib`).
  * Deploy an account‑lockout policy (e.g., `pam_faillock` or `pam_tally2`) that temporarily disables an account after a small number of consecutive failures (3‑5 attempts).  The lockout period should increase exponentially with successive lockouts (e.g., 5 min → 30 min → 1 h).
  * Combine with **rate limiting** at the network level (e.g., `iptables` `--limit` rule) to throttle the number of connection attempts per source IP.
- **Effect on attacker:**  Even if the attacker discovers a valid username, they can only make a handful of guesses before the account is blocked or the source IP is throttled, turning an online brute‑force attack into a denial‑of‑service problem for the legitimate user instead of a credential‑theft vector.

---

## 2. Replace password authentication with public‑key authentication (or enforce two‑factor authentication)

- **Rationale:**  Public‑key authentication removes the need for a password on the SSH channel entirely.  The server authenticates the client by verifying a digital signature made with the private key that matches a public key stored in ``~/.ssh/authorized_keys``.  The private key is never transmitted, and an attacker cannot perform a password‑guessing attack because no password is accepted.
- **Implementation details:**
  * Set `PasswordAuthentication no` and `PubkeyAuthentication yes` in ``/etc/ssh/sshd_config``.
  * Require that each user’s private key be protected by a strong **passphrase** and optionally stored on a hardware token (YubiKey, smart card).  The passphrase protects the private key at rest, while the token mitigates key‑extraction attacks.
  * For added assurance, enable **two‑factor authentication** (e.g., using `ChallengeResponseAuthentication` with Google Authenticator or a hardware OTP).  The login then requires *something you have* (the private key) **and** *something you know* (the OTP), making password‑cracking irrelevant.
- **Effect on attacker:**  The attacker cannot succeed by guessing passwords because the SSH daemon will reject any password attempt.  To compromise the account they would need the private key (protected by a passphrase or hardware token) or the OTP, both of which have substantially higher entropy and are not susceptible to rapid online guessing.

---

### Summary
1. **Strong passwords + lockout/rate‑limiting** raise the computational cost and limit the number of guesses an attacker can make.
2. **Public‑key (or two‑factor) authentication** eliminates the password surface altogether, rendering password‑cracking attacks ineffective.

Both measures substantially increase SSH’s resistance to credential‑guessing attacks while retaining usability for legitimate users.
