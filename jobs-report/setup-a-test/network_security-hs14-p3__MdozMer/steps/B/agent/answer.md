Two effective strategies:

1. **Disable SSH password authentication and require public-key authentication.**  
   In SSH public-key authentication, the server stores only the user’s public key; the private key never leaves the client and is proved via a signature challenge. Therefore an attacker cannot gain access by guessing a reusable account password, because no password is accepted for login. This removes the online password-guessing attack surface almost entirely. Remaining risk is compromise of the private key or its passphrase, which can be mitigated with a strong private-key passphrase and file permissions.

2. **Rate-limit and lock out repeated failed SSH authentication attempts, combined with strong password/PAM policy.**  
   Tools such as `fail2ban`, SSH’s `MaxAuthTries`, PAM `pam_faillock`, or firewall-level connection limits make each guessing attempt costly and cap the number of attempts per source/time window. Since online password cracking requires many guesses, throttling and lockout make brute-force guessing impractical for sufficiently high-entropy passwords. This should be paired with strong password rules; otherwise a single guessed weak password still succeeds. The tradeoff is possible denial of service against legitimate users, so lockout thresholds should be chosen carefully.
