# Question B — Two Strategies to Increase SSH's Resistance to Password Cracking Attacks

## Answer

SSH (Secure Shell) provides remote shell access over an encrypted channel, but it typically authenticates users with passwords. This makes SSH a high-value target for offline and online password cracking attacks. The following two strategies significantly increase SSH's resistance.

---

### Strategy 1: Enforce Strong Password Policies (High Entropy Passwords)

**Claim:** Requiring passwords with high entropy — long, complex, and unpredictable — dramatically increases the cost of brute-force and dictionary attacks.

**Reasoning:** The fundamental metric in password security is **entropy**, measured in bits. A password's entropy determines the expected number of guesses an attacker must try before finding the correct password. If a password is chosen uniformly from a search space of size $N$, the entropy is $\log_2(N)$ bits, and the expected number of guesses is $N/2$.

For a random lowercase ASCII password of length $L$, the search space is $26^L$, giving entropy $L \cdot \log_2(26) \approx L \cdot 4.7$ bits. A 6-character lowercase password has only $\approx 28$ bits of entropy — easily crackable in seconds on modern hardware. In contrast, a 16-character password drawn from the full ASCII printable character set (94 characters) has $16 \cdot \log_2(94) \approx 105$ bits of entropy, making exhaustive search infeasible even with billions of guesses per second.

SSH enforces this via the `pam_pwquality` module (on Linux) or equivalent pluggable authentication modules, which administrators can configure with directives such as:

- `minlen 16` — minimum password length of 16 characters.
- `ucredit -1`, `lcredit -1`, `dcredit -1`, `ocredit -1` — require at least one uppercase letter, one lowercase letter, one digit, and one special character.
- `dictcheck 1` — reject passwords found in a dictionary file.

By forcing high-entropy passwords, the attacker's offline cracking effort becomes computationally infeasible. Even with an ASIC cluster capable of $10^{12}$ hash guesses per second, a 80-bit-entropy password would require approximately $2^{79}$ guesses, which corresponds to $\approx 10^{23}$ seconds — many orders of magnitude beyond any realistic timeframe.

**Trade-off:** Users may resort to writing down passwords or reusing them across services, partially undermining the security benefit.

---

### Strategy 2: Use SSH Key-Based Authentication (Replace Passwords with Public-Key Cryptography)

**Claim:** Replacing password authentication with SSH public-key authentication eliminates password cracking entirely, because the attacker cannot reverse-engineer a private key from the corresponding public key.

**Reasoning:** With SSH key-based authentication, the client possesses a **private key** (typically an RSA key of 4096 bits or an Ed25519 key, or an ECDSA key of 256–521 bits), and the server has the corresponding **public key** stored in the `~/.ssh/authorized_keys` file. The SSH protocol uses a challenge-response mechanism based on digital signatures:

1. The server generates a random nonce.
2. The client signs the nonce (along with session metadata) with its private key.
3. The server verifies the signature using the stored public key.

This protocol proves possession of the private key without ever transmitting it over the network. An eavesdropper (Eve) who captures the protocol exchange obtains only the public key, the nonce, and the signature — none of which can be used to derive the private key.

The security of RSA keys relies on the **integer factorization problem**: given a 4096-bit modulus $N = p \times q$, recovering $p$ and $q$ is believed to be computationally infeasible with current algorithms and technology. Similarly, Ed25519 keys rely on the **Elliptic Curve Discrete Logarithm Problem (ECDLP)** over the Curve25519, which provides 128-bit security with only a 256-bit key.

Even if an attacker gains full access to the server's `authorized_keys` file, they obtain only public keys, which are useless for forging authentication without the corresponding private keys. The private key itself, if protected by a strong passphrase, is effectively invulnerable to cracking (assuming the underlying key exchange problem remains hard).

**Note:** The user must still protect the private key file (typically `~/.ssh/id_ed25519` or `~/.ssh/id_rsa`). If the key is stored without a passphrase, physical theft of the client machine grants full access. Therefore, it is best practice to protect private keys with a strong passphrase and/or store them in a hardware security module (HSM), smart card, or TPM.

**Trade-off:** Requires key management infrastructure (key generation, distribution, rotation, and revocation), which can be burdensome in large-scale deployments. Keys must also be backed up and securely destroyed when decommissioned.

---

### Summary

| Strategy | Mechanism | Security Impact |
|----------|-----------|-----------------|
| **1. Strong password policies** | Enforce high-entropy passwords via PAM modules (minimum length, character diversity, dictionary rejection). | Makes brute-force and dictionary attacks computationally infeasible by expanding the search space to $\geq 2^{80}$ possibilities. |
| **2. SSH key-based authentication** | Replace password login with public-key cryptography (RSA ≥ 4096-bit, Ed25519, or ECDSA). | Eliminates password-cracking attack surface entirely; the security reduces to the hardness of the underlying asymmetric cryptographic problem. |

Both strategies can be used in combination for defense in depth: key-based authentication is the primary mechanism, with strong passwords protecting the private key passphrase and serving as a fallback when keys are unavailable.
