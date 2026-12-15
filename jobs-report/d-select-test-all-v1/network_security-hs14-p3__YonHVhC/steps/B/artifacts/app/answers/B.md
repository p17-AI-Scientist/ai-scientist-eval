# Question B – Attacks Against SSH (2 points)

**Two practical strategies to increase SSH’s resistance to password‑cracking attacks**

1. **Disable password authentication and enforce public‑key (or certificate) authentication**
   - By setting `PasswordAuthentication no` (and optionally `ChallengeResponseAuthentication no`) in */etc/ssh/sshd_config*, an SSH server no longer accepts password‑based logins.  Attackers can no longer perform online password‑guessing or brute‑force attempts because the authentication step requires possession of a private key that matches an authorized public key in *~/.ssh/authorized_keys*.
   - Public‑key authentication is resistant to dictionary attacks: the server never receives a password, and the cryptographic challenge (a signed message) cannot be guessed without the private key.  The security then rests on the strength and secrecy of the private key (preferably an RSA/ed25519 key with a strong passphrase) rather than a low‑entropy password.

2. **Enforce rate limiting / login throttling and use Fail2Ban or similar intrusion‑prevention tools**
   - Configure `MaxAuthTries` (e.g., `MaxAuthTries 3`) and `LoginGraceTime` in *sshd_config* to limit the number of authentication attempts per connection.
   - Deploy a daemon such as **Fail2Ban** that monitors `/var/log/auth.log` (or the journal) for repeated failed SSH login attempts and automatically adds the offending IP address to a firewall rule (e.g., `iptables` or `nftables`) for a configurable ban period.
   - Rate limiting dramatically raises the cost for an attacker performing online password‑guessing because each IP can only try a handful of passwords before being blocked, turning a rapid brute‑force attack into a time‑consuming, low‑throughput effort.

These two measures—eliminating password authentication altogether and actively throttling any remaining password attempts—together make SSH far more resistant to password‑cracking attacks.
