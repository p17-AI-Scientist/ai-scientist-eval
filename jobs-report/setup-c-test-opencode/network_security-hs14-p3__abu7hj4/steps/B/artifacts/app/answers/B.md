# Answer B: Two Strategies to Increase SSH's Resistance to Password Cracking Attacks

## Strategy 1: Disable Password Authentication and Use Key-Based Authentication

The most effective strategy is to **disable password-based SSH authentication entirely** and require users to authenticate with SSH public-key cryptography instead. In this approach, the SSH server is configured with `PasswordAuthentication no` in `sshd_config`, and clients must present a valid private key that corresponds to an authorized public key on the server.

**Why this works:**
- Password-based authentication is inherently vulnerable to both online brute-force attacks (repeated SSH login attempts) and offline dictionary/brute-force attacks if the password hash is ever obtained (e.g., via server compromise, because SSH typically stores password hashes in `/etc/shadow`).
- Key-based authentication replaces the password with a mathematical key pair. An attacker would need to solve the discrete logarithm problem (for RSA keys) or the elliptic-curve discrete logarithm problem (for ECDSA/Ed25519 keys), which is computationally infeasible with current technology for adequately sized keys (e.g., 2048-bit RSA or 256-bit ECC).
- The private key itself can be protected by a passphrase, adding an additional factor that is only used locally on the client and never transmitted over the network.
- This eliminates the attack surface for password cracking entirely: no password is ever sent over the network, no password hash is used in the authentication exchange, and there is no server-side password verification that can be targeted.

## Strategy 2: Enforce Strong Passwords Combined with Rate Limiting on Authentication Attempts

This strategy uses a **two-pronged defense** against password cracking: (a) requiring passwords with sufficient entropy to make brute-force attacks computationally infeasible, and (b) limiting the rate of authentication attempts to slow or prevent online attacks.

### (a) Strong Password Policy

Configure the system (e.g., via PAM modules such as `pam_pwquality` or `pam_cracklib`) to enforce passwords that are:
- **Long enough**: At least 12–16 characters, exponentially increasing the brute-force key space.
- **High entropy**: Requiring a mix of uppercase, lowercase, digits, and special characters, or alternatively encouraging long passphrases. A 12-character password drawn from ~95 printable ASCII characters has a search space of 95¹² ≈ 5.4 × 10²³ possible combinations, which is computationally infeasible to exhaustively search.
- **Not based on dictionary words or common patterns**: Reducing the effectiveness of dictionary and rule-based attacks (e.g., John the Ripper, Hashcat wordlists with mangling rules).

**Why this works:**
- The security of password-based SSH authentication fundamentally depends on password entropy. Higher entropy makes exhaustive search impractical even with specialized hardware.
- Dictionary-based attacks and rule-based wordlist attacks (common in tools like Hashcat) rely on human-chosen passwords having low entropy. Enforcing complexity rules defeats these techniques.

### (b) Rate Limiting Authentication Attempts

Configure SSH and the system to limit the rate of authentication attempts, for example:

- **`MaxAuthTries` in `sshd_config`**: Restrict the number of authentication attempts per connection (e.g., `MaxAuthTries 3`), forcing attackers to open a new connection for each attempt, which is slow and detectable.
- **`LoginGraceTime` in `sshd_config`**: Limit the time allowed for authentication (e.g., 30–60 seconds), closing idle or stalled connections.
- **External intrusion prevention** such as `fail2ban`: Monitor SSH authentication logs and automatically add temporary firewall rules (iptables/ufw) to block IP addresses after a configurable number of failed attempts.

**Why this works:**
- Online brute-force attacks are limited by network latency and the rate at which new connections can be opened. Rate limiting directly increases the time cost of each attack attempt.
- Fail2ban and similar tools provide dynamic, automated defense that can respond to active scanning and brute-force campaigns in real time.
- Together with strong passwords, rate limiting ensures that even a determined attacker cannot practically exhaust the password space through online attempts before being blocked.
