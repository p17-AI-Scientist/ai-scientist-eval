# Question C.2 – Publicly readable verification keys

**Answer:**

Storing the public verification keys in files that are readable by anyone is **not** a security risk.  The reasoning is as follows.

1. **Nature of the keys used for verification**
   * The signature‑checking routine needs the *public* part of the signing key pair.  By definition, a public key can be known by anyone without compromising the ability to produce a valid signature.  The security of a digital signature scheme rests entirely on the secrecy of the *private* key; the public key is meant to be distributed widely so that anyone can verify signatures.

2. **Attacker capabilities with a public key**
   * Possessing the public key allows an adversary only to *verify* signatures, not to *forge* them.  To forge a signature that passes verification, the attacker would need the corresponding private key, which remains secret.  Therefore, exposing the public verification key does not enable the attacker to create malicious binaries that would be accepted by the verifier.

3. **Potential confusion with private keys**
   * A common mistake would be to store the *private* signing key (or any secret material) in a public location.  That would indeed be a severe security breach because the attacker could then generate arbitrarily signed code.  The question explicitly mentions “the keys it uses to check the code signatures,” which are the verification keys, i.e., the public keys.

4. **Practical considerations**
   * Many real‑world systems (e.g., package managers, TLS implementations, code‑signing infrastructures) publish public keys or certificates in publicly accessible repositories so that users and tools can perform verification without privileged access.  This design is intentional and does not weaken security.

5. **Conclusion**
   * As long as the implementation stores **only** the public verification keys in publicly readable files and keeps the private signing keys securely protected (e.g., in a hardware security module or a restricted directory), there is no security risk introduced by the public accessibility of those files.

Hence, the described implementation does **not** constitute a security risk.
