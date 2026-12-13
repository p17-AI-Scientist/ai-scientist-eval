**Answer B**

1. **Enforce strong, rate‑limited passwords (e.g., minimum entropy + login throttling).**  

   *Reasoning:*  
   - SSH’s password authentication is vulnerable to online brute‑force attacks because an attacker can try many password guesses over the network.  
   - By imposing a minimum password entropy (e.g., at least 12 characters with a mix of upper‑/lower‑case letters, digits, and symbols) the search space grows exponentially, making exhaustive guessing computationally infeasible.  
   - Adding server‑side rate limiting (e.g., `MaxAuthTries`, `LoginGraceTime`, or a PAM module such as `pam_faillock`) forces a delay after each failed attempt, reducing the number of guesses an attacker can make per unit time. The combination of a large password space and throttling raises the expected time to crack a password beyond practical limits.

2. **Require two‑factor authentication (2FA) for SSH logins.**  

   *Reasoning:*  
   - 2FA adds an independent factor (something the user *has* – e.g., a time‑based one‑time password (TOTP) token, a hardware security key, or a push notification) in addition to the password (something the user *knows*).  
   - Even if an attacker eventually discovers the password via offline dictionary attacks on captured traffic (unlikely for SSH, but possible if password hashes are leaked elsewhere), they still cannot complete the authentication without the second factor.  
   - Implementations such as `google-authenticator` (TOTP) or `ssh‑key‑based` certificates combined with `pam_u2f` provide cryptographically strong, time‑limited tokens that drastically reduce the success probability of password‑guessing attacks.  

Both strategies increase the effort required for an attacker: the first makes the password itself harder to guess and limits guess attempts; the second makes a correct password insufficient for authentication, effectively rendering password‑only cracking attacks ineffective.
