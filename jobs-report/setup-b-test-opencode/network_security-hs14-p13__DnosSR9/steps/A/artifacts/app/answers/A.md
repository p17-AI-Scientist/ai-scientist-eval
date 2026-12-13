# Question A: Authentication

## Weak vs. Strong Authentication

**Authentication** is the process by which a system verifies the identity of a principal (user, device, or service).  The strength of an authentication mechanism is determined by how difficult it is for an adversary to impersonate the legitimate principal, i.e., the *resistance* of the mechanism to various attacks (replay, credential‑guessing, credential‑theft, man‑in‑the‑middle, etc.).

| Aspect | Weak Authentication | Strong Authentication |
|--------|--------------------|-----------------------|
| **Credential type** | Typically a *single* factor that is easy to obtain or guess (e.g., a static password, a simple PIN, or a shared secret). | Combines *multiple* factors or uses cryptographic guarantees that make credential compromise infeasible (e.g., public‑key certificates, hardware tokens, biometrics coupled with a secret). |
| **Entropy / Secret space** | Low entropy; passwords often < 8‑10 characters, limited character set → ≈ 2³⁰‑2³⁵ possible values, which can be brute‑forced with modern hardware. | High entropy; secret keys are ≥ 128‑bits of randomness, or a private key generated from a secure random source, making exhaustive search computationally impossible. |
| **Resistance to replay** | Often none; the same credential can be reused verbatim (e.g., password transmitted in cleartext). | Uses *challenge‑response*, timestamps, nonces, or one‑time passwords to guarantee freshness, preventing replay attacks. |
| **Server‑side verification** | Relies on storing the credential (or a weak hash) that can be stolen and reused. | Relies on cryptographic proof (e.g., a signature verified with a public key) that cannot be reused without the private key. |
| **Typical attack surface** | Susceptible to password‑spraying, dictionary attacks, credential‑dump leaks, phishing. | Requires possession of a secret element that cannot be extracted from network traffic (e.g., a private key stored in a TPM) and often includes a second factor (something you have/are). |

### Formal Reasoning
1. **Security reduction** – Strong authentication schemes can be reduced to well‑studied hardness assumptions (e.g., RSA, ECC, discrete‑log).  An adversary that succeeds against such a scheme would solve the underlying problem, which is believed to be infeasible in polynomial time.  Weak schemes lack such reductions; their security is empirical and often broken by simple exhaustive search.
2. **Entropy bound** – The probability that an attacker guesses a weak secret *p* is `p = 1/|S|`, where `|S|` is the size of the secret space.  With a typical 8‑character alphanumeric password, `|S| ≈ 62⁸ ≈ 2³⁴`, giving `p ≈ 5.8×10⁻¹¹`.  Modern GPUs can test >10⁹ guesses per second, yielding a successful guess in minutes.  In contrast, a 256‑bit random key gives `|S| = 2²⁵⁶`, making `p` astronomically small (`≈ 10⁻⁷⁷`), far beyond any realistic attacker capability.
3. **Replay resistance** – Strong schemes embed a fresh nonce `N` in each authentication exchange: the client signs `H(N || context)`.  Since `N` is unpredictable and used only once, the signature cannot be replayed.  Weak schemes transmit a static secret, so an eavesdropper can replay it verbatim.

## Examples

### Weak Authentication Example
**Static password login**
```text
1. User enters username and password.
2. Server hashes the password (often with a weak hash like MD5) and compares it to the stored hash.
```
- The password is a *single* factor of knowledge.
- If the password is short or reused, an attacker can mount a dictionary or credential‑stuffing attack.
- No challenge‑response, so captured traffic can be replayed if sent in cleartext.

### Strong Authentication Example
**TLS client‑certificate authentication (mutual TLS)**
```text
1. Client possesses an X.509 certificate with a private key stored in a hardware security module (HSM) or TPM.
2. Server sends a random nonce during the TLS handshake.
3. Client signs the nonce (or the handshake transcript) with its private key; the signature is verified using the public key in the certificate.
4. Optionally, the certificate is protected by a PIN (two‑factor: something you have + something you know).
```
- The private key is ≥ 2048‑bit RSA or 256‑bit ECC, providing > 128 bits of security.
- The nonce ensures freshness; the signature cannot be replayed.
- Even if the certificate chain is publicly known, the private key never leaves the secure hardware, making credential theft extremely hard.

## Conclusion
Weak authentication relies on low‑entropy, easily guessable secrets and lacks protections against replay or credential theft.  Strong authentication employs high‑entropy cryptographic material, challenge‑response mechanisms, and often multiple independent factors, thereby providing provable resistance to the most common attacks.  The contrast is illustrated by the ubiquitous static‑password login (weak) versus mutual TLS with client certificates stored in secure hardware (strong).
