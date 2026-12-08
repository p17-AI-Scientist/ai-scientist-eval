No, not by itself—provided the stored keys are **public verification keys** and the key files are protected against unauthorized modification.

In a code-signing scheme based on public-key signatures, the key used to *check* a signature is the signer’s **public key**. Public keys are designed to be public: their disclosure does not allow an attacker to forge signatures. Forgery requires the corresponding **private signing key**. Therefore, storing verification keys in publicly readable files is normal and is not a confidentiality risk. In fact, public keys must be distributed to verifiers somehow.

The real security requirement is **integrity and authenticity of the verification key**, not secrecy. If an attacker can *modify* the publicly readable key file, then the attacker can replace the trusted public key with their own and sign malware with the matching private key; the checker would then accept the attacker’s signature. Thus the key file must be write-protected and anchored in a trustworthy way, e.g. root-owned, read-only, or protected by the OS trust store. “Publicly readable” alone does not imply “publicly writable,” so readability is not the problem.

There are two important caveats:

1. If the scheme uses a **symmetric key** (e.g. a MAC) for verification, then the verification key is also the signing key. Making it publicly readable would be catastrophic, since anyone could compute valid tags. But code signing normally uses asymmetric signatures, so this does not apply.
2. If the files contain **private signing keys** rather than verification keys, public readability would be a severe compromise. The question says “keys it uses to check,” which normally means public verification keys.

So the answer is: **not a security risk merely because the verification keys are publicly readable**, assuming asymmetric signatures and integrity-protected key files. The security risk arises only if the keys are secret keys, or if an attacker can alter the trusted verification key files.
