# Answer B – Strengthening SSH Against Password‑Cracking Attacks

When an attacker attempts to obtain a valid SSH login by guessing passwords (online brute‑force or credential‑stuffing), the defender can employ several complementary measures that raise the cost of each guess and/or reduce the attack surface. Two effective strategies are:

---

## 1. Enforce Strong, High‑Entropy Password Policies (and Prefer Key‑Based Authentication)

- **What it does:** By requiring passwords that are long (≥12–16 characters), include multiple character classes (uppercase, lowercase, digits, symbols), and are not based on dictionary words, the *search space* for a brute‑force attacker grows exponentially.  For example, a 12‑character password drawn from a 94‑character printable‑ASCII set yields 94¹² ≈ 4.7 × 10²³ possible combinations, far beyond realistic online cracking rates.
- **Why it matters for SSH:** SSH authentication is performed over an encrypted channel, so the attacker cannot capture clear‑text passwords.  The only way to test a guess is to send an authentication request to the server.  Each failed attempt consumes network time and server resources; with a sufficiently large password space the probability of a successful guess within a reasonable time frame becomes negligible.
- **Additional reinforcement – key‑based authentication:** Public‑key authentication replaces passwords entirely.  The private key is never transmitted, and an attacker must either obtain the private key file (which can be protected by a passphrase) or crack the passphrase.  Deploying keys for all users *eliminates* the password‑cracking vector for SSH.
- **Rigorous reasoning:** The expected number of guesses for a uniformly random password of length *L* from an alphabet of size *A* is \(\frac{A^{L}}{2}\).  With the above policy, even at an optimistic online guess rate of 100 attempts per second, the expected time to succeed exceeds centuries, making the attack impractical.

---

## 2. Deploy Rate‑Limiting and Account‑Lockout Mechanisms (e.g., `sshd_config` settings, PAM, fail2ban)

- **What it does:** Configure the SSH daemon and associated authentication modules to throttle repeated failed login attempts.  Typical measures include:
  - `MaxAuthTries` in */etc/ssh/sshd_config* to limit the number of authentication attempts per connection (default 6).
  - `LoginGraceTime` to close idle connections quickly.
  - PAM‑based *account lockout* (e.g., `pam_faillock` or `pam_tally2`) that blocks an account after *N* consecutive failures for a defined lockout period.
  - Host‑based intrusion‑prevention tools such as **fail2ban** that monitor `/var/log/auth.log` for repeated SSH failures and automatically insert a temporary iptables rule to drop traffic from the offending IP.
- **Why it matters for SSH:** Online password‑cracking is limited by the number of authentication attempts the server will accept before taking action.  By reducing the allowed attempts and imposing exponential back‑off or temporary bans, the attacker’s effective guess rate drops from tens or hundreds per second to a handful per hour, dramatically increasing the total time required to exhaust the password space.
- **Rigorous reasoning:** Suppose an attacker can send 100 guesses/second in the absence of limits.  With `MaxAuthTries=3` per TCP connection and a 5‑minute ban per offending IP, the attacker’s practical rate drops to roughly 3 / (5 min) ≈ 0.01 guesses per second.  The expected time to succeed for a 12‑character password (≈4.7 × 10²³ possibilities) becomes >10¹⁹ years, effectively thwarting the attack.

---

## Summary

1. **Strong, high‑entropy passwords (or better, public‑key authentication)** increase the theoretical search space, making brute‑force infeasible.
2. **Rate‑limiting and account‑lockout mechanisms** curb the *actual* number of guesses an attacker can make, turning a high‑speed attack into a low‑frequency nuisance.

Both strategies work synergistically: even if an attacker somehow obtains a password dictionary, the rate‑limiting controls keep the cracking speed far below the threshold needed to succeed within any realistic timeframe.
