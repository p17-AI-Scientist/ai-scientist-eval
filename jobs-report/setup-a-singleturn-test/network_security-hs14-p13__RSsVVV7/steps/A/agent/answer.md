# Question A – Authentication  

## 1. Definition of weak vs. strong authentication  

| Aspect | Weak Authentication | Strong Authentication |
|--------|--------------------|------------------------|
| **Security goal** | Proves *something the user knows* (typically a low‑entropy secret) with little resistance to guessing, replay, or man‑in‑the‑middle attacks. | Proves *something the user knows, has, or is* with high entropy and/or cryptographic protection, making offline/online attacks computationally infeasible. |
| **Entropy of the credential** | Small (often ≤ 20 bits). Typical passwords are short, dictionary‑based, or reused across sites. | Large (≥ 80 bits of security). Credentials are long, randomly generated, or combined with a second factor that cannot be guessed. |
| **Verification mechanism** | Simple comparison (plaintext or unsalted hash) or a single‑factor check. No protection against replay or eavesdropping. | Uses cryptographic protocols (e.g., salted hashes, challenge‑response, public‑key signatures, one‑time passwords, biometric matching) that provide confidentiality, integrity, and resistance to replay. |
| **Resistance to attacks** | Susceptible to offline dictionary attacks, credential stuffing, password spraying, replay, phishing, and social‑engineering. | Resistant to the above; an attacker must either break the cryptographic scheme (≈ 2^‑k work) or possess the physical token/biometric trait. |
| **Typical deployment** | Legacy systems, low‑risk services, or environments where convenience outweighs security. | High‑risk services (online banking, VPN, privileged admin access, critical infrastructure) where the cost of compromise is high. |

### Formal reasoning  

- **Weak authentication** relies on a secret *s* that lives in a space *S* with |S| ≈ 2²⁰. An adversary who obtains a hash or can observe the authentication exchange can perform a brute‑force search in *O(|S|)* time, which is feasible on commodity hardware.  
- **Strong authentication** requires a secret drawn from a space *T* where |T| ≥ 2⁸⁰, or adds a factor that is *non‑guessable* (e.g., a hardware token that produces a fresh value for each session). The best known attack costs ≈ 2⁸⁰ operations, which is computationally infeasible with current technology.

## 2. Example of weak authentication  

**Scenario:** A web application asks users to log in with a username and a password that is stored as an unsalted SHA‑1 hash.  

- **Why it is weak:**  
  1. Passwords are typically chosen from a dictionary of common words; the effective entropy is far below 20 bits.  
  2. The hash is unsalted, so the same password yields the same hash for all users, enabling rainbow‑table attacks.  
  3. An eavesdropper who captures the hash (e.g., via a compromised database) can run an offline dictionary attack and recover the password without interacting with the server.  

- **Result:** The authentication provides only “something you know” with low entropy and no protection against replay or credential reuse.  

## 3. Example of strong authentication  

**Scenario:** Access to a corporate VPN uses **multi‑factor authentication (MFA)** consisting of:  

1. **Something you know:** a 12‑character random password stored as a salted bcrypt hash (≈ 2⁶⁰ work factor).  
2. **Something you have:** a hardware security token (e.g., YubiKey) that implements the FIDO2 standard, generating a signed, per‑session public‑key credential via an elliptic‑curve (P‑256) challenge‑response.  

- **Why it is strong:**  
  1. The password’s entropy (> 60 bits) makes exhaustive offline search impractical; bcrypt’s computational cost further raises the attack cost.  
  2. The hardware token never reveals a static secret; it signs a server‑provided nonce, guaranteeing freshness and resistance to replay.  
  3. The signature verification uses public‑key cryptography; an attacker must either compromise the private key (protected by the token’s tamper‑resistant hardware) or steal the password, both of which are infeasible without physical access.  

- **Result:** The authentication satisfies the definition of strong authentication: at least two independent factors with high entropy and cryptographic protection, providing ≈ 2⁸⁰ security against realistic adversaries.  

---  

**Conclusion:**  
Weak authentication relies on low‑entropy, easily guessable secrets and offers little protection beyond a simple “something you know” check. Strong authentication combines high‑entropy credentials with cryptographic protocols and (often) additional factors, raising the effective security level to the point where feasible attacks are computationally prohibitive. This distinction guides system designers in selecting the appropriate mechanism according to the sensitivity of the protected resource.
