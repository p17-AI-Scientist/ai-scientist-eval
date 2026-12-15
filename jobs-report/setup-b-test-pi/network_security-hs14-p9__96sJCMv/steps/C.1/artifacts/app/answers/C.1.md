## Question C.1: Why Code Signing Is Not a Complete Defense Against Malware

Code signing does **not** constitute a complete defense against malware because the cryptographic primitive that digital signatures solve is **authentication** and **integrity**, not **benignity** or **correctness**.

### What code signing actually guarantees

A digital signature over a binary provides two guarantees:

1. **Authenticity**: The code was indeed signed by the holder of a specific private key (whose public key is embedded in a certificate chain trusted by the OS).
2. **Integrity**: The code has not been altered since it was signed. Any bit-level modification would cause signature verification to fail.

In formal terms, if `sig = Sign(privKey, hash(p))`, then verifying `Verify(pubKey, sig, hash(p))` tells us only that *someone possessing the corresponding private key produced this exact binary*. It does **not** assert anything about what the binary *does*.

### Why this is insufficient against malware

1. **A malicious developer can sign their own malware.** The entire point of code signing is to bind a binary to the identity of the signer. If the signer *is* the attacker, the signature is perfectly valid and will be verified successfully — but the code is still malicious. Code signing assumes the signer is trustworthy; it cannot verify that trustworthiness.

2. **Code signing does not verify behavior.** There is no cryptographic mechanism in code signing that inspects or certifies that the program's functionality is harmless. A trojan, ransomware, or spyware can be signed, and the OS will happily execute it once the signature checks out.

3. **Stolen or compromised certificates can be used.** If an attacker obtains (via theft, social engineering, or supply-chain compromise) a legitimate developer's private signing key, they can sign malware while masquerading as a trusted entity. The signature is valid, but the software is not from the certificate holder's intent.

4. **Even legitimately signed software can contain vulnerabilities.** A developer may unknowingly ship code with a buffer overflow or other flaw that enables exploitation. Code signing certifies the code hasn't changed, not that it's free of exploitable bugs.

### Conclusion

Code signing solves the problem of **unauthorized modification and identity spoofing**, but it does **not** solve the problem of **malicious intent**. A complete defense against malware would require behavioral analysis, sandboxing, least-privilege execution, or other mechanisms that go beyond authentication and integrity alone.
