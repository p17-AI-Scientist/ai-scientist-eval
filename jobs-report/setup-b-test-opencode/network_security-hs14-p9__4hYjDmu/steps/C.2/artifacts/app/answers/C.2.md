# C.2 Is Storing Public Keys in Publicly Readable Files a Security Risk?

## Short Answer

**No — storing public keys is not itself a security risk.** Public keys are, by design of public-key cryptography, meant to be public. Anyone must be able to obtain a public key in order to verify a digital signature.

**However, the *implementation* described is a security risk** if the signature-checking code accepts whatever key file it finds at a well-known publicly readable path, without any guarantee that the correct key was placed there.

## Detailed Analysis

### Why Public Keys Are Meant to Be Public

Public-key (asymmetric) cryptography works on a key pair:

- The **private key** must be kept secret by its owner. It is used to *create* signatures.
- The **public key** is derived from the private key but cannot be used to reconstruct it (under standard assumptions such as the hardness of factoring or discrete logarithms). It is used to *verify* signatures.

The entire model of digital signatures assumes that verifiers obtain the signer's public key from *some* channel. Keeping it secret would defeat the purpose — no one could verify the signature.

### Why the Implementation Is Vulnerable

The question describes an implementation that looks for signature-checking keys in **"publicly readable files"** (i.e., files in a world-readable or world-writable directory such as `/etc/signing-keys/` or a user-writable path). The vulnerability is not that the keys are *readable* — it is that the system does not also guarantee the **integrity** and **authenticity** of the key files themselves.

#### Attack Scenario: Key Substitution

1. The attacker has write access (or some form of injection capability) to the directory where public key files are stored.
2. The attacker replaces the legitimate developer's public key with **their own** public key.
3. The attacker signs their own malicious code with the corresponding private key (which the attacker controls).
4. The signature-checking code loads the (now attacker-controlled) public key from the publicly readable file and successfully verifies the attacker's forged signature.
5. The malicious code is accepted as "authentic" and executed.

The verification succeeds cryptographically — the signature *is* valid — but it validates against the **wrong key**. The system's trust is subverted.

#### Why This Is Not a Non-issue

One might argue: "But the attacker had write access to the key directory in the first place — if they have write access, they could just drop the malware directly and bypass the check." This misses the point. In many real deployments:

- The malware might arrive through a **different** channel (e.g., a compromised package repository), and the system's signature check is the *only* remaining defense.
- An attacker might achieve write access to the key directory via a **different vulnerability** (e.g., a race condition, symlink attack, or misconfigured permissions) without being able to directly inject the malicious binary.
- In **multi-user systems** or environments with **user-level code execution** and **root-level verification**, an unprivileged user could corrupt the key store while only the privileged code performs the check.

### The Correct Design

Public keys **should** be stored in publicly readable files — but those files must be **protected against modification**. This is typically achieved by one of:

1. **Root-owned, read-only files**: The directory and files are owned by root with permissions `0555` (readable by all, writable only by root).
2. **Cryptographic key pinning**: The system bootstraps key material from a trusted source (e.g., embedded in firmware, signed by a hardware-rooted trust anchor) and does not rely on an externally updatable file.
3. **Certificate chains**: Instead of storing raw public keys, the system stores a small set of CA root certificates (protected as above) and uses X.509 certificate chains to authenticate the signing key. The certificates themselves carry their own signatures, and a broken chain is rejected.
4. **Verified updates**: If key files are updated remotely, the update mechanism must itself be integrity-protected (e.g., signed by a hardware security module or a separate, well-protected key).

## Conclusion

Storing public keys in publicly readable files is **not a security risk** per se — public keys are intended to be public. However, if those files are also **publicly writable** (or if the system blindly trusts whatever key file it finds without ensuring the file's integrity), then it **is a serious security risk** because it enables key substitution attacks that subvert the entire code-signing trust model. The critical property is not that the keys are *readable*, but that they are **tamper-evident**.
