We need answer two strategies to increase SSH resistance to password cracking attacks. Need rigorous reasoning. Need exact content answer file. Need consider SSH password cracking attacks: online brute force vs offline if key files? Strategies: disable password authentication and use public key authentication, use fail2ban/rate limiting? Increase password complexity/strong passwords, use PAM modules, rate limiting, MaxAuthTries, deny root login, use 2FA. Need list two. Need explain. Since question says password cracking attacks. Could be "use key-based authentication instead of passwords" (eliminates password cracking) and "rate-limit / lock out after failed attempts" or "strong password policy + bcrypt/slow hash?" SSH stores no password hash typically; password auth uses system PAM. Offline cracking possible if private key passphrase? Hmm.

Need likely exam expects from lecture: SSH password guessing can be mitigated by: using public-key authentication, disabling password authentication; using one-time passwords/2FA; fail2ban; restricting access; strong passwords; changing default port? We need two strategies. Need rigorous reasoning.

Let's craft Markdown. Two strategies: 1) Replace password authentication with public-key authentication (disable PasswordAuthentication), so no reusable password is transmitted/guessed. 2) Enforce rate limiting/account lockout after failed attempts and strong password policy (or 2FA). Need "increase resistance to password cracking attacks", maybe two: use strong passphrases and slow key derivation? Let's think.

SSH password cracking attacks: if attacker can intercept? SSH encrypts password. Cracking usually online guessing against sshd. Strategies:
- Use public key authentication and disable password auth (best).
- Use fail2ban / MaxAuthTries / rate limiting to slow online brute force.
- Use strong, high-entropy passwords and PAM password quality.
- Use two-factor authentication.
- Restrict SSH access via firewall/VPN.
- Disable root login.
Need only two. We can mention one advantage. Need answer format as file only. Should be concise.

Need ensure "rigorous reasoning for each claim". We can say public-key auth: private key never sent; server stores public key; guessing password no longer yields access; attacker would need private key or passphrase, and passphrase cracking is offline only if key stolen, can be mitigated strong passphrase. Rate limiting: Each failed attempt costs time; account lockout/fail2ban reduces number of guesses per time, making online brute force infeasible for high entropy; but DoS tradeoff. Good.

Need final only Markdown.