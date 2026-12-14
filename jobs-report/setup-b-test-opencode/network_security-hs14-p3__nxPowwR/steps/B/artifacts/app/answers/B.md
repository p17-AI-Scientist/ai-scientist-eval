# Question B — Answer

Two effective strategies to increase SSH's resistance to password cracking attacks are **public-key authentication** and **rate limiting / account lockout policies**.

---

## Strategy 1: Replace passwords with public-key authentication

**Mechanism:** Configure SSH to accept only public-key authentication (`PasswordAuthentication no`, `PubkeyAuthentication yes` in `sshd_config`). Each client generates an asymmetric key pair (e.g., Ed25519 or RSA ≥ 4096 bits), and the public key is placed in `~/.ssh/authorized_keys` on the server. Authentication proceeds via a challenge-response protocol where the server proves that the client possesses the corresponding private key (without transmitting it).

**Why it resists cracking:** Password cracking relies on the attacker guessing or enumerating passwords from a finite, relatively low-entropy space. Human-chosen passwords are typically short (6–12 characters), drawn from a small alphabet, and often follow predictable patterns (dictionary words, common substitutions). An exhaustive search of a 10-character alphanumeric password space (~62^10 ≈ 8 × 10^17 possibilities) is feasible for well-resourced attackers using GPUs or ASICs in weeks or months.

Public-key authentication, by contrast, relies on the hardness of a mathematical problem (integer factorization for RSA, discrete logarithms for DSA/ECDSA, or the hardness of lattice/syndrome decoding for newer schemes like Ed25519). The private key is typically 256–4096 bits long, and no known algorithm can derive the private key from the public key within any feasible time frame. Even with unlimited computational resources and millions of authentication attempts, the attacker cannot forge a valid signature without the private key. Thus, password-cracking techniques (dictionary attacks, brute-force, rainbow tables) become entirely irrelevant.

**Caveat:** The private key itself should be protected by a strong passphrase to defend against offline theft of the key file. However, the attack surface is vastly smaller than that of password-based SSH.

---

## Strategy 2: Rate limiting and account lockout (brute-force mitigation)

**Mechanism:** Configure SSH to throttle or block authentication attempts. Two complementary approaches are:

- **In-SSH rate limiting:** Set `MaxAuthTries` in `sshd_config` (e.g., to 3), which forces the server to close the connection after a small number of failed authentications, requiring the attacker to re-establish the TCP connection and re-authenticate for each attempt. Combined with `LoginGraceTime`, this dramatically slows down online brute-force attacks.

- **Host-based intrusion prevention:** Use tools such as **fail2ban**, which monitors `auth.log` for repeated SSH failures and dynamically adds firewall rules (`iptables`/`nftables`) to block the offending IP address for a configurable period. This can escalate from a temporary ban to a permanent block.

**Why it resists cracking:** An attacker performing an online brute-force attack must interact with the SSH daemon for every guess. Each attempt requires:

1. Establishing a TCP connection.
2. Negotiating the SSH protocol (key exchange and host-key verification).
3. Performing the authentication exchange.

This means the attack speed is bounded by the network latency and the server's processing capacity, not by the attacker's computational power. With `MaxAuthTries = 3` and fail2ban, an attacker can make at most a handful of guesses per IP before being locked out. To scale up, the attacker must rotate through a large pool of IP addresses (e.g., using botnets or cloud instances), which increases cost and complexity.

For offline cracking (e.g., after obtaining the SSH server's host private key or a captured authentication log), rate limiting does not help directly. However, it is the primary defense against the far more common **online brute-force attack**, which is the most practical threat vector in real-world SSH exposure.

**Complementary hardening:** Disable password authentication entirely (Strategy 1) and require only key-based logins is the strongest defense. But when passwords must remain enabled, rate limiting is the essential second line of defense.
