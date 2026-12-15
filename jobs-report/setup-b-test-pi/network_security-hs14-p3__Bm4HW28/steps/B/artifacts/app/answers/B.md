# Answer to Question B

**Two strategies to increase SSH's resistance to password‑cracking attacks**

---

## 1. Enforce strong, high‑entropy passwords *and* password‑based authentication limits

| Action | Why it helps against cracking |
|--------|------------------------------|
| **Password complexity policy** (minimum length ≥ 12, inclusion of upper‑case, lower‑case, digits, symbols) | Increases the size of the search space \(\approx 94^{12}\) making brute‑force attacks computationally infeasible. |
| **Account lockout / delay after failed attempts** (e.g., `MaxAuthTries 3` and `LoginGraceTime` in `sshd_config`) | Limits the number of guesses per connection and forces the attacker to wait or open a new TCP session, drastically reducing the guess‑rate. |
| **Use of PAM modules such as `pam_pwquality` or `pam_tally2`** | Enforces the complexity policy and tracks failed attempts across all services, preventing credential‑spraying across multiple hosts. |
| **Disallow empty passwords (`PermitEmptyPasswords no`)** | Removes the trivial case where an empty password would be instantly accepted. |

**Reasoning**: SSH password authentication is vulnerable because the server must check each password guess locally. By raising the entropy of legitimate passwords and throttling the number of guesses per connection, the *effective* password‑guess rate for an attacker is reduced from millions per second (online dictionary attack) to a handful per hour, making offline cracking irrelevant for the online scenario.

---

## 2. Replace password authentication with public‑key authentication *and* harden the SSH daemon

| Action | Why it helps against cracking |
|--------|------------------------------|
| **Disable password login (`PasswordAuthentication no`)** and require `PubkeyAuthentication yes` | An attacker can no longer perform password guessing; the only feasible attack is to obtain the private key, which is protected by a passphrase and stored locally. |
| **Enforce key‑type and size restrictions** (e.g., `HostKeyAlgorithms ssh-ed25519,ssh-rsa-sha2-512` and `PubkeyAcceptedKeyTypes ssh-ed25519`) | Guarantees the use of algorithms with large security margins (≥128‑bit security), preventing attacks that exploit weak keys. |
| **Use `AuthorizedKeysFile` with `restrict`/`command=` options** | Limits what a compromised key can do, reducing the impact if a key is ever stolen. |
| **Enable `MaxAuthTries` and `LoginGraceTime`** even for key auth | Still protects against DoS attempts that flood the server with authentication requests. |

**Reasoning**: Public‑key authentication eliminates the password‑guess surface entirely. The server validates a digital signature that can only be produced with knowledge of the private key; guessing the private key is computationally infeasible given modern key sizes. By disabling password logins the SSH service becomes resistant to all forms of password‑cracking (online dictionary, credential‑spraying, brute‑force), leaving only the (harder) problem of stealing a private key, which can be mitigated by encrypting the key with a strong passphrase and storing it securely.

---

## Summary
1. **Strengthen and limit passwords** – longer, complex passwords together with login throttling dramatically reduce the feasible guess rate.
2. **Prefer public‑key authentication and disable passwords** – removes the password attack vector altogether and relies on cryptographic proofs that are far harder to forge.

Both measures can be applied simultaneously; the second provides the strongest protection, while the first is a useful fallback when password‑based logins are still required for legacy users.
