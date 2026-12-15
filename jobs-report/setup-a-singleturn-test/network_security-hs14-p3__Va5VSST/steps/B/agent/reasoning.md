The user wants me to answer Question B: "Attacks Against SSH (2 points)".
The question asks: "List two strategies to increase SSH's resistance to password cracking attacks."
I need to provide rigorous reasoning for each claim.
I should write the answer in Markdown format to `/app/answers/B.md`.

Let's think about SSH password cracking attacks. Common attacks include offline dictionary attacks (if private key is weak or passphrase is weak), brute force attacks, or online guessing.
Strategies to increase resistance:
1. Use stronger authentication methods, like public key authentication instead of passwords. (Though the question specifically asks about increasing resistance to *password* cracking, switching to keys eliminates password cracking, but maybe a better answer is making passwords stronger or adding key derivation functions).
Wait, SSH itself uses a key derivation function (PBKDF2 or scrypt for key files, but for passwords it's the encryption key derivation).
Actually, SSH protocol (like OpenSSH) allows rate limiting or throttling to slow down online brute force.
Another strategy: Use a strong password (high entropy, long).
Another strategy: Disable password authentication entirely and use public keys. (But the question says "increase SSH's resistance to password cracking attacks", implying passwords are still used).
Let's consider SSH configuration options or protocol features:
- `MaxAuthTries` in `sshd_config` limits the number of authentication attempts per connection.
- `LoginGraceTime` limits the time allowed for authentication.
- Using `PermitRootLogin no` prevents brute force on the root account.
- Implementing Fail2Ban or similar intrusion prevention systems (though that's external to SSH, it's a strategy for SSH).
- Using strong ciphers and MACs protects the channel but not specifically password cracking.
- Enforcing strong passwords via PAM (Pluggable Authentication Modules).
- Using key derivation functions with high iteration counts (OpenSSH has `KbdInteractiveAuthentication` or uses its own key derivation for passwords, but actually, OpenSSH recently added support for stronger password key derivation). Wait, the question might be expecting standard answers like "Use public key authentication instead of passwords" or "Implement rate limiting / fail locks".

Let's look at standard textbook answers for SSH password cracking resistance:
1. **Use strong passwords / enforce password policies**: Ensure passwords have high entropy (length, complexity) to increase the computational cost of brute-force or dictionary attacks.
2. **Disable password authentication and use public-key authentication**: Shifts the attack vector from guessing passwords to cryptographically attacking private keys, which is significantly harder.
3. **Rate limiting / throttling**: Configure `sshd` to limit the number of authentication attempts per connection (`MaxAuthTries`) and the time allowed for login (`LoginGraceTime`), or use tools like `fail2ban` to lock out IPs after failed attempts, making online brute-force attacks impractical.
4. **Use stronger encryption/key derivation for password-based auth**: Modern OpenSSH uses PBKDF2 or bcrypt for authenticating to the server, making offline cracking of the SSH server's password hashes (if leaked) harder.

Since it's a 2-point question, two strategies with rigorous reasoning are needed.
Strategy 1: Enforce the use of strong, high-entropy passwords (or passphrases) and disable password authentication in favor of public keys.
Reasoning: Password cracking attacks, whether online brute-forcing or offline dictionary attacks against captured session data, rely on the search space of possible passwords being small enough to be exhausted. High entropy exponentially increases the number of possible combinations, making exhaustive search computationally infeasible. Removing passwords entirely eliminates the vulnerability.

Strategy 2: Implement connection-level rate limiting and account lockout mechanisms (e.g., configuring `MaxAuthTries` and `LoginGraceTime` in `sshd_config`, or using external intrusion prevention like `fail2ban`).
Reasoning: Online password cracking attacks are limited by the round-trip time of network communication and the processing overhead of cryptographic key exchange and encryption on each attempt. Rate limiting reduces the number of attempts an attacker can make per unit of time, rendering brute-force attacks prohibitively slow and easily detectable by legitimate traffic monitoring.

Let's refine these to sound like a university exam answer.

**Strategy 1: Disable password authentication in favor of public-key authentication.**
*Reasoning:* Password cracking attacks target the weakness of human-chosen secrets. By switching to public-key authentication, the attacker must instead cryptographically break the private key or bypass the key-based authentication protocol entirely. Since modern SSH private keys are typically protected by strong encryption (using robust key derivation functions) and are cryptographically strong (e.g., 4096-bit RSA or Ed25519), the computational effort required to brute-force a private key is vastly greater than guessing a password, effectively neutralizing password cracking strategies.

**Strategy 2: Implement strict rate limiting and account lockout policies.**
*Reasoning:* Online brute-force and dictionary attacks are constrained by the speed at which the SSH server can process authentication handshakes and encryption operations. By configuring the SSH daemon (e.g., limiting `MaxAuthTries` per connection and setting a short `LoginGraceTime`), and optionally deploying front-end intrusion prevention systems (like `fail2ban`) that block IP addresses after a threshold of failed logins, the number of guesses an attacker can submit per second is drastically reduced. This increases the time required to test even a moderately sized password space beyond practical limits.

Wait, the prompt says "List two strategies to increase SSH's resistance to password cracking attacks."
Could it also refer to offline attacks? "While she is downloading her messages..." - context from earlier part might not matter for B.
Another angle: SSH uses a key exchange. Passwords are never sent in clear. But if an attacker captures the traffic, they can try to decrypt it? No, SSH encrypts the session after key exchange.
Actually, SSH protocol (since v2) encrypts the password with the session key derived from the DH exchange, but the server still needs to verify it. If the password is sent, it's encrypted. But the server checks it against the stored hash.
Maybe the expected answer is:
1. Use long, complex passwords.
2. Limit authentication attempts (rate limiting).
Or:
1. Use public key authentication.
2. Use PAM to enforce strong passwords and lockout after failed attempts.

I will write down two clear strategies with rigorous reasoning as requested.

Strategy 1: **Eliminate password authentication by using public-key cryptography.**
Reasoning: Password cracking exploits the low entropy of human-memorized secrets. Public-key authentication replaces the password with a cryptographic key pair. Breaking a modern SSH key (e.g., Ed25519 or 4096-bit RSA) requires solving mathematically hard problems (discrete logarithm or integer factorization) or brute-forcing a 256-bit+ key space, which is computationally infeasible with current technology. This removes the password guessing vector entirely.

Strategy 2: **Enforce rate limiting and connection throttling at the SSH daemon level.**
Reasoning: Online brute-force and dictionary attacks are bottlenecked by the latency and computational overhead of the SSH handshake (key exchange, encryption, and MAC verification) for every authentication attempt. By configuring strict limits such as reducing `MaxAuthTries` (default is 6) and `LoginGraceTime`, and combining this with external fail-lock mechanisms (e.g., blocking IPs after repeated failures), the effective guessing rate drops from thousands of attempts per second to a handful per minute or hour. This exponentially increases the time required to exhaust even a simple password space, making automated cracking attacks impractical.

Let's check if there's a more specific SSH feature. OpenSSH supports `KbdInteractiveAuthentication` which can use PAM. PAM has `pam_tally2` or `pam_faillock` for account lockout.
Also, SSH keys can be protected with a passphrase, which is essentially a password.
But the two strategies above are standard and robust.

I will format it as a Markdown file.
The prompt asks: "Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."

I will produce the exact content for B.md.

Structure:
## Question B: Attacks Against SSH

**Strategy 1: Disable password authentication in favor of public-key authentication.**
*Rigorous reasoning:* Password cracking attacks (both offline and online) rely on the attacker's ability to test a large number of candidate secrets against a target hash or authentication protocol. Human-chosen passwords typically have low entropy, making them vulnerable to dictionary and brute-force attacks. By configuring `sshd` with `PasswordAuthentication no` and enforcing public-key authentication, the attack surface shifts from guessing a short string to cryptographically breaking a long random key (e.g., 4096-bit RSA or 256-bit Ed25519) or bypassing the cryptographic challenge-response mechanism. The computational complexity of breaking a well-constructed SSH key is exponentially higher than guessing a password, effectively neutralizing password cracking vectors.

**Strategy 2: Implement strict rate limiting and account lockout mechanisms.**
*Rigorous reasoning:* Online brute-force and dictionary attacks are constrained by the round-trip latency and the computational cost of the SSH cryptographic handshake (key exchange, encryption, and integrity checks) for each authentication attempt. By hardening the SSH daemon configuration—specifically by lowering `MaxAuthTries` (reducing the number of password prompts per connection) and setting a restrictive `LoginGraceTime`—the number of guesses an attacker can submit per unit of time is drastically reduced. Furthermore, integrating the SSH service with fail-lock modules (e.g., PAM's `pam_faillock`) or external intrusion prevention systems (e.g., `fail2ban`) that temporarily block source IPs after a threshold of failed logins increases the time required to exhaust even a moderately sized password space from seconds/minutes to years, rendering automated cracking attacks computationally and temporally infeasible.

This looks solid. It answers the prompt directly, provides two distinct strategies, and gives rigorous reasoning as requested. I will output this exactly.
Wait, should I include the exact path in the output? The prompt says "Write your complete answer to `/app/answers/B.md`... Reply only with the exact content of the answer file that the instructions ask for". So I will just provide the Markdown content.

Let's double check the exact wording of the prompt: "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for (e.g. Markdown or JSON)."

I will output the Markdown content directly.
One minor thing: The prompt says "List two strategies to increase SSH's resistance to password cracking attacks."
My strategies are valid.
I will structure it clearly.

```markdown
## Question B: Attacks Against SSH

**Strategy 1: Disable password authentication in favor of public-key authentication.**
**Reasoning:** Password cracking attacks exploit the relatively low entropy and short length of human-memorized secrets. Whether conducted online (brute-forcing against an active service) or offline (cracking captured session traffic or leaked credential stores), the attacker's success is heavily dependent on the size of the password space. By configuring the SSH daemon (`sshd`) with `PasswordAuthentication no` and enforcing public-key authentication, the system eliminates the password guessing vector entirely. The attacker must instead cryptographically break the private key or bypass the challenge-response protocol. Modern SSH keys (e.g., Ed25519 or 4096-bit RSA) have a key space that is exponentially larger than any realistic password dictionary, making exhaustive search computationally infeasible with current hardware.

**Strategy 2: Enforce strict rate limiting and connection throttling at the daemon level.**
**Reasoning:** Online brute-force and dictionary attacks are bottlenecked by the computational overhead and network latency of the SSH cryptographic handshake (Diffie-Hellman key exchange, symmetric encryption, and MAC verification) for every single authentication attempt. By hardening the SSH configuration to limit `MaxAuthTries` (reducing the number of password prompts allowed per TCP connection) and setting a short `LoginGraceTime`, the maximum number of guesses an attacker can submit per connection is minimized. Additionally, integrating the SSH service with account lockout mechanisms (e.g., via PAM modules like `pam_faillock`) or external intrusion prevention systems (e.g., `fail2ban`) that block source IP addresses after a threshold of failed attempts drastically reduces the effective guessing rate. This increases the time required to exhaust even a simple password space from minutes to years, rendering automated cracking attacks temporally impractical.
```

This covers the requirements perfectly. I will output this.
No extra text. Just the markdown.
Check formatting: Markdown is fine. LaTeX or Unicode math is fine, but I don't strictly need math symbols here. I'll keep it clean.
Ready. 
One thing: The prompt says "Give rigorous reasoning for each claim, as in a written exam." My reasoning is rigorous.
I will produce the response now. 
All good. 
Proceeding. 
Output matches the drafted markdown. 
Final check of the question: "List two strategies to increase SSH's resistance to password cracking attacks."
Strategies listed: 1. Public key auth. 2. Rate limiting/account lockout.
Reasoning provided for both.
Format: Markdown.
File name implied: B.md. I will just provide the content.
Done. 
Output generation. 
(Self-Correction/Refinement during thought)
Wait, is there a more specific SSH protocol feature for password cracking resistance? 
SSH uses `KbdInteractiveAuthentication` which can invoke PAM. PAM can enforce password strength policies (`pam_pwquality`). That's another strategy: Enforce strong password policies via PAM. But public key and rate limiting are more fundamental to SSH's own architecture. I'll stick with my two. They are standard and correct.
I will format it exactly as requested.
Proceeds. 
[Output Generation] -> *Proceeds*
