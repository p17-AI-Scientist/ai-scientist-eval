# C.1 Why Code Signing Is Not a Complete Defense Against Malware

## What Code Signing Solves

A digital signature on a program solves two specific cryptographic problems:

1. **Integrity** — The signature certifies that the binary has not been altered since it was signed. Any modification to the code (even a single bit) causes signature verification to fail.

2. **Authentication / Non-repudiation** — The signature proves that the program was signed by the holder of the private key corresponding to the embedded public key (or certificate). An attacker who does not possess that key cannot forge a valid signature.

In formal terms, a signature scheme provides *existential unforgeability under chosen-message attack (EUF-CMA)*: an adversary who only has the public key cannot produce a new valid (message, signature) pair.

## Why This Is Not Sufficient as a Malware Defense

Code signing does **not** solve the problem of determining whether the signed code is *benign* or *malicious*. Specifically:

### 1. A legitimate developer can sign malicious code

Code signing guarantees *who* wrote the code and that it has not been *tampered with*, but it says nothing about the *intent* or *behavior* of the code. A developer who creates malware can sign it with their own (legitimate) key, and the signature will verify perfectly. From the verifier's perspective, the code is "authentic" — but it is still malware.

This is the fundamental point: **signatures authenticate provenance, not trustworthiness.** The user must already trust the signer, which is an assumption outside the scope of the cryptographic guarantee.

### 2. The signing key can be compromised

If an attacker obtains the developer's private signing key (through theft, insider threat, supply-chain compromise, or a vulnerable key store), the attacker can sign their own malware using that key. The signature will verify successfully, and the malware will be treated as legitimate.

### 3. Vulnerable software is indistinguishable from safe software by a signature

A program may be perfectly signed yet contain exploitable vulnerabilities (buffer overflows, use-after-free, etc.). Code signing does not analyze code for correctness or safety — it only checks the signature. A zero-day exploit in a widely trusted, properly signed application (e.g., browser, office suite) is just as dangerous as unsigned malware.

### 4. First-run trust is required

The verifier must trust the *root of trust* — the certificate authority (CA) or key pair that issued the signing certificate. If the CA is compromised, issues a certificate to an attacker, or the system's trust store is manipulated, code signing provides no protection.

## Conclusion

Code signing is a defense against **unauthorized modification** and **impersonation**, not against **malicious intent** or **bugs**. It answers the question *"Did this code come from the claimed developer and has it been altered?"* — but it does not answer *"Is this code safe to run?"* Therefore, code signing is a useful layer of defense but not a complete one.
