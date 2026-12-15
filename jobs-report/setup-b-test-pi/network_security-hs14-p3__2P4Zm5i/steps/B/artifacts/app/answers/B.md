# Question B — Two Strategies to Increase SSH's Resistance to Password Cracking

## Strategy 1: Rate Limiting and Account Lockout

### Description

Implement mechanisms that limit the rate of authentication attempts, either per source IP address or globally on the server, and optionally enforce account lockout after a threshold of consecutive failed logins. Common tools include **Fail2Ban**, which monitors authentication logs and dynamically updates firewall rules (e.g., iptables or nftables) to temporarily ban IPs exhibiting suspicious behavior, and SSH's built-in `MaxAuthTries` directive.

### Why it works

Password cracking attacks against SSH are typically **online brute-force or dictionary attacks**: the attacker repeatedly guesses passwords by submitting them over the encrypted SSH connection. Rate limiting directly counteracts this by imposing a practical upper bound on the number of guesses per unit of time.

For example, if Fail2Ban bans an IP after 5 failed attempts within 60 seconds, and each ban lasts 10 minutes, the attacker can attempt at most 5 guesses every 10 minutes — or at most **30 guesses per hour**. For a password of 8 alphanumeric characters (≈48 bits of entropy), this means exhaustive search is completely infeasible, and even targeted dictionary attacks against common passwords would require years or decades.

### SSH configuration

```
# In /etc/ssh/sshd_config:
MaxAuthTries 3
MaxSessions 2
LoginGraceTime 30
```

Combined with Fail2Ban (installed on the server), this provides layered defense-in-depth: `sshd` limits concurrent and per-connection attempts, while Fail2Ban tracks historical behavior and bans repeat offenders.

### Trade-offs

- **False positives**: Legitimate users who mistype their password repeatedly may be temporarily locked out. Mitigate by allowing reasonable thresholds and whitelist mechanisms.
- **DoS via IP spoofing**: If attackers use many distinct IPs, rate limiting per-IP is less effective. Counter with IP reputation filtering and geographic blocking.

---

## Strategy 2: Increase the Key Derivation Function (KDF) Work Factor

### Description

SSH derives the session key from the shared secret using a Key Derivation Function (KDF). By increasing the KDF work factor — specifically, the number of iterations for the PBKDF2 algorithm — each password guessing attempt becomes significantly more computationally expensive. This is configured via the `KdfOptions` directive (in newer OpenSSH versions, `KdfIterations`).

### Why it works

When SSH authenticates using password-based methods (e.g., `PasswordAuthentication` or `KeyboardInteractive`), the server runs a PBKDF2-like KDF to derive session keys from the password. This KDF involves many iterations (hundreds of rounds of a hash function), which is intentional: it makes each password guess **deliberately slow**.

By increasing the number of KDF iterations, we make every online guess more expensive in CPU time. For example, if the KDF takes 200 ms per guess instead of 20 ms, the effective guess rate drops from 50 guesses/second to 5 guesses/second — a 10× slowdown. Since the KDF runs on the server (which is controlled by the defender), increasing its cost only penalizes the attacker.

### SSH configuration

```
# In /etc/ssh/sshd_config:
KdfOptions 1            # or higher values where applicable
# In newer OpenSSH versions:
KdfIterations 1000000   # example: 1 million iterations
```

The appropriate value should be chosen so that each KDF invocation takes roughly 100–500 ms on the server hardware, balancing security against legitimate user experience.

### Trade-offs

- **Increased login latency for legitimate users**: Every successful login also pays the KDF cost. On very low-end servers, this could be noticeable but is generally acceptable.
- **Not a complete defense**: An attacker with access to a powerful GPU or ASIC farm could still attempt large-scale guessing, though the cost increases linearly with iteration count.

---

## Conclusion

The two strategies — **rate limiting/account lockout** and **increasing the KDF work factor** — address password cracking from complementary angles:

1. **Rate limiting** restricts the *quantity* of guesses an attacker can make, making brute-force impractical by imposing time constraints.
2. **Higher KDF work factor** increases the *cost per guess*, making each attempt computationally expensive.

Together, they provide strong resistance against online password cracking. A third complementary strategy (not listed, but relevant) is to **disable password authentication entirely and require key-based authentication**, which eliminates the attack surface of weak or guessable passwords.
