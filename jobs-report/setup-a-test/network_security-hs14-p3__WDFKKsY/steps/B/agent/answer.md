**Two strategies to increase SSH’s resistance to password-cracking attacks:**

1. **Disable password authentication and require public-key authentication.**  
   SSH public-key authentication uses a private key that never leaves the client and is not guessable like a password. If the server sets `PasswordAuthentication no` and `PubkeyAuthentication yes`, an attacker cannot mount online password-guessing attacks against SSH accounts at all. This removes the password attack surface rather than merely slowing it down.

2. **Rate-limit and lock out repeated failed authentication attempts.**  
   Configure controls such as `MaxAuthTries`, connection-rate limiting, login delays, account lockout after repeated failures, or tools like Fail2ban to block source IPs after several failed logins. This reduces the number of password guesses an attacker can make per unit time, making online brute-force and dictionary attacks impractical. Ideally, combine this with strong passwords and/or multi-factor authentication for defense in depth.
