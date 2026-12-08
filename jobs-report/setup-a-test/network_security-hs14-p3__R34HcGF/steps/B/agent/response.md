

### Answer to Question B

To increase SSH's resistance to password cracking attacks, the following two strategies can be employed:

1. **Replace Password Authentication with Public Key Authentication**
   **Rigorous Reasoning:** Password authentication is inherently vulnerable to brute-force and dictionary attacks, as attackers can attempt a vast number of password combinations rapidly. Public key authentication replaces the password with an asymmetric key pair (e.g., RSA or Ed25519). The private key required for authentication is mathematically derived from a large prime number space, making it computationally infeasible for an attacker to guess the private key through brute force. By configuring the SSH daemon (`sshd`) to disable password authentication (`PasswordAuthentication no`) and enforce key-based login, the attack vector for password cracking is effectively eliminated.

2. **Implement Rate Limiting and Account Lockout Mechanisms**
   **Rigorous Reasoning:** Brute-force attacks rely on the ability to perform a high volume of authentication attempts in a short period. Implementing rate limiting (e.g., using `MaxAuthTries` in `sshd_config` or external tools like `fail2ban`) restricts the number of failed login attempts allowed from a single IP address within a specific timeframe. If the threshold is exceeded, the mechanism blocks the IP address or locks the user account for a defined duration. This significantly slows down the attack, increasing the time and computational cost required to guess a password to impractical levels.