# Question B — Two Strategies to Increase SSH's Resistance to Password Cracking Attacks

---

## Strategy 1: Use strong key-based authentication and disable password authentication

**Claim:** Replacing password-based SSH authentication with public-key authentication eliminates password cracking attacks entirely, since there is no shared secret transmitted or verified during the handshake — only cryptographic proofs involving private keys that never leave the client.

**Reasoning:** Password-based SSH authentication inherently exposes a shared secret that can be targeted by both online attacks (brute-forcing login attempts through the SSH service) and offline attacks (if an attacker compromises the server and extracts the hashed passwords from `/etc/shadow`). Even with server-side password hashing (e.g., bcrypt or Argon2), a compromised password file enables offline brute-force or dictionary attacks at arbitrary speed, unthrottled by network latency or connection limits.

Public-key authentication, by contrast, is built on asymmetric cryptography: the server proves the client's identity by having the client sign a challenge with their private key. The private key never traverses the network, and there is no password — or shared secret — for an attacker to crack. The security rests entirely on the secrecy of the private key file on the client, which can be further protected by a local passphrase (a short password used only to decrypt the key at rest, not for authentication over the network). By disabling password authentication entirely (`PasswordAuthentication no` in `sshd_config`), SSH is made impervious to all password-based cracking, both online and offline.

---

## Strategy 2: Implement rate limiting and connection throttling (e.g., fail2ban, MaxAuthTries)

**Claim:** Enforcing strict limits on the number of authentication attempts per connection and per source IP address significantly slows or blocks online brute-force attacks, raising the computational and temporal cost of password cracking to infeasibility.

**Reasoning:** Online password cracking against SSH proceeds by repeatedly attempting to authenticate with different passwords. Without any rate limiting, an attacker can send thousands of authentication attempts per second per source IP address. Two complementary mechanisms can mitigate this:

1. **`MaxAuthTries` in `sshd_config`** limits the number of authentication attempts permitted per TCP connection (default is 6). Once the limit is reached, the server disconnects the client regardless of the outcome, preventing a single connection from exhausting a large password space. The attacker must establish new connections, incurring TCP handshake overhead.

2. **Host-based intrusion prevention** (e.g., `fail2ban`, `tcpd`/`hosts.deny`, or iptables rate limiting) monitors authentication logs and automatically blocks the source IP address of any host that exceeds a threshold of failed login attempts within a given time window. A failed attacker is denied all traffic — not just SSH — from that IP for a configurable ban period.

Together, these mechanisms force an attacker to distribute attempts across many IP addresses and rate them very slowly, turning what would be a tractable brute-force attack into one that is computationally expensive and easily detected. Additionally, using a non-standard SSH port ("security through obscurity," in practice a supplementary measure) and limiting `MaxSessions` can further raise the cost of automated attack tooling.
