# Question B: Attacks Against SSH — Two Strategies to Increase Resistance to Password Cracking

## Strategy 1: Enforce Strong Passwords with Minimum Complexity Requirements

SSH itself does not enforce password strength; it delegates password authentication to the operating system's PAM (Pluggable Authentication Modules) layer or to a custom authentication backend. To increase resistance to password cracking, administrators should enforce policies that require **long, complex passwords**.

**Reasoning:**

The security of password-based SSH authentication relies on the computational cost of testing each guess. Brute-force and dictionary attacks iterate over candidate passwords, hashing each with the server's password hash algorithm (e.g., SHA-512 crypt via `shadow`). The effective key space of a password is $2^{\ell \log_2 n}$, where $\ell$ is the length and $n$ is the character-set size (e.g., 94 printable ASCII characters). A minimum length of 16+ characters drawn from all four character classes (lowercase, uppercase, digits, symbols) yields an effective entropy exceeding $80$ bits, making offline brute-force infeasible even for well-resourced attackers.

On Linux systems this is enforced via PAM modules such as `pam_pwquality` or `pam_cracklib`, which reject passwords below a configured strength threshold. Combined with a **password hash algorithm that incorporates a work factor** (e.g., `yescrypt` or `bcrypt` with `rounds` parameter), each guessing attempt becomes computationally expensive — directly increasing the attacker's cost per guess.

**In summary:**

- Longer, more complex passwords increase the search space exponentially, making brute-force attacks impractical.
- Modern, memory-hard hashing with a configurable work factor (e.g., $yescrypt$ or $bcrypt$ with high $N$) increases the time cost per guess, turning an attack that would take hours on weak hashes into one that would take centuries.

## Strategy 2: Deploy Key-Based Authentication (Public-Key Cryptography) and Disable Password Authentication

Replace password-based SSH login entirely with **SSH public-key authentication**, which uses asymmetric cryptography (e.g., Ed25519 or RSA ≥ 4096-bit) for identity verification. Password authentication is then **disabled** on the server (`PasswordAuthentication no` in `sshd_config`).

**Reasoning:**

Password-based SSH is vulnerable to several distinct attack classes:

| Attack vector | Vulnerability |
|---|---|
| Dictionary / wordlist attacks | Passwords often drawn from a limited, predictable distribution |
| Brute-force | Feasible if passwords are short or low-entropy |
| Credential stuffing | Reuse of breached credentials across services |
| Keylogging / phishing | Social-engineering or malware can harvest passwords |
| Man-in-the-middle | Passive eavesdropping on authentication exchanges |

Public-key authentication eliminates all of these threats:

- The attacker must obtain the **private key** (a randomly generated 256-bit Ed25519 or 4096-bit RSA key), which provides $\sim 128$ bits of security. Brute-forcing a private key is computationally infeasible.
- The SSH protocol only ever transmits a challenge signed by the client's private key (via `rsa-sha2-256` or `ssh-ed25519`), so a password is never transmitted over the network. This prevents eavesdropping, man-in-the-middle relay, and keylogging.
- Private keys are stored locally and can be protected by an additional passphrase (adding a second factor), stored in an SSH agent, or kept on a hardware token.

By disabling password authentication entirely, the server eliminates password-cracking as an attack surface. This is the single most effective countermeasure, as it replaces a weak secret (short human-memorizable password) with a cryptographically strong secret (a $256$-bit random key) and removes the network-exposed password verification channel.

**In summary:**

- Public-key authentication provides $\sim 128$ bits of security (Ed25519), far exceeding any realistic human-chosen password entropy.
- Disabling password authentication removes the entire category of password-cracking attacks from consideration.

---

**References:**

- OpenSSH manual: `ssh_config(5)`, `sshd_config(5)`, `sshd(8)`
- NIST SP 800-63B: Digital Identity Guidelines — Authentication and Lifecycle Management
- Böhme et al., "The Security of Password Hashing in the Scrypt and Argon2 Designs", 2016 (on memory-hard functions for password hashing)
