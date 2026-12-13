# Question C.2: Storing Public Keys in Publicly Readable Files — Security Risk?

## Answer

**No, this is not a security risk.** Storing the keys used to verify code signatures in publicly readable files is not only acceptable — it is the **expected and standard practice**.

### Reasoning

Code signing is built on **public-key (asymmetric) cryptography**. In this scheme, each key pair consists of:

- A **private key** (`sk`), which must be kept **strictly secret**. Only the legitimate software publisher holds this key, and it is used to *produce* digital signatures.
- A **public key** (`pk`), which is designed to be **widely distributed**. Anyone can obtain the public key and use it to *verify* signatures produced by the corresponding private key.

The security of the system relies on the computational infeasibility of deriving the private key from the public key (based on problems such as integer factorization in RSA or the discrete logarithm problem in DSA/ECDSA). Knowing the public key gives an attacker **no advantage** in forging signatures, because:

$$\text{Given } pk \text{ and } m, \text{ it is computationally infeasible to find } \sigma \text{ such that } \text{Verify}(pk, m, \sigma) = 1$$

### What Happens If the Public Key Is Publicly Readable?

- **An attacker can read the public key** — this is expected. Verification software needs it.
- **An attacker can *not* forge signatures** — they do not possess the private key, and deriving it from the public key is computationally infeasible.
- **An attacker *can* publish arbitrary, unsigned code** — but without the private key, they cannot make it pass signature verification. The operating system or runtime will reject unsigned (or improperly signed) executables.
- **An attacker *can* modify the publicly readable file** to replace the public key with their own — **but this is a separate problem**, not caused by the file being publicly readable. It is a problem of **file integrity** and **secure key distribution** (e.g., using certificate authorities, hardware roots of trust, or out-of-band verification). This risk exists regardless of whether the file permissions are world-readable.

### Comparison: Public Key vs. Private Key in Public Files

| Key type | Should be public? | Risk if publicly readable |
|----------|-------------------|---------------------------|
| **Public key** (`pk`) | **Yes** — by design | **No risk** — this is the entire point |
| **Private key** (`sk`) | **Never** — must be secret | **Catastrophic** — attacker can forge signatures |

### Conclusion

Storing public keys in publicly readable files is **not a security risk**. In fact, public keys **must** be publicly accessible so that anyone can verify signatures. The critical secret that must be protected is the **private key**. Confusing these two is a fundamental misunderstanding of how public-key cryptography works.
