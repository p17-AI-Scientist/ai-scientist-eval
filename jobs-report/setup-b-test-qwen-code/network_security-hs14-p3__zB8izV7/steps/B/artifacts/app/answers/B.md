# Answer to Question B

## Strategy 1: Enforce Strong Password Policies

Implement server-side password strength requirements so that passwords are sufficiently long and complex to make brute-force and dictionary attacks computationally infeasible.

**How:** The SSH daemon (`sshd`) can integrate with PAM (Pluggable Authentication Modules) to enforce policies such as:
- **Minimum length** (e.g., ≥ 16 characters), which exponentially increases the brute-force search space. A 16-character password drawn from a 94-character keyboard set has $94^{16} \approx 4.1 \times 10^{31}$ possible combinations — far beyond the reach of any practical GPU or cloud-based cracking rig.
- **Complexity requirements** (mandatory mix of uppercase, lowercase, digits, and special characters), which reduces the effectiveness of dictionary attacks that rely on common words.
- **Dictionary blocking**, which rejects passwords that appear in known wordlists (e.g., `rockyou.txt`).

**Why this works:** Password cracking resistance is fundamentally a function of entropy. A strong password policy directly increases the minimum entropy of any user-chosen password, raising the computational cost of guessing to prohibitive levels regardless of whether the attacker performs an online or offline attack.

---

## Strategy 2: Use Public-Key Authentication Instead of Passwords

Replace password-based authentication entirely with SSH public-key cryptography (RSA, Ed25519, ECDSA, etc.).

**How:** Each client generates an asymmetric key pair. The public key is placed in the server's `~/.ssh/authorized_keys` file. During the SSH handshake, the server proves the client's identity by having the client sign a challenge with the private key — something the server can verify with the public key without ever receiving the private key.

**Why this works:** Public-key authentication eliminates password cracking attacks altogether, since no shared secret is exchanged or verified by password comparison. The private key remains on the client machine and is never transmitted. Even if the private key is stored as a file on disk, cracking it requires breaking the underlying asymmetric algorithm (e.g., factoring a 2048-bit RSA modulus or solving the discrete logarithm problem for Ed25519), which is computationally infeasible with current technology. Additionally, private keys can be protected by a separate passphrase, adding a second factor that is only used locally and never traverses the network.

---

## Summary

| Strategy | Mechanism | Impact on Cracking Resistance |
|---|---|---|
| Strong password policies | Increase password entropy via length, complexity, and dictionary filtering | Makes guessing computationally infeasible |
| Public-key authentication | Replace passwords with asymmetric crypto | Eliminates password-based attacks entirely |
