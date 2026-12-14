# Question C.2 – Storing verification keys in publicly readable files

## Short answer
Yes, making the verification keys **publicly readable** is a security risk **if the files can be modified by an attacker**.  The confidentiality of a *public* verification key is not a problem – it is meant to be distributed – but the *integrity* and *authenticity* of the key material must be protected.  If an attacker can replace the key file with his own key, he can sign malicious binaries and have them accepted as legitimate.

---

## Detailed reasoning

1. **What key is stored?**
   *Signature verification* uses the **public key** (or a certificate containing the public key) of the signer.  By definition the public key is not secret; it can be distributed openly without enabling an attacker to forge signatures.
   
2. **Confidentiality is not the issue**
   * The cryptographic security of a digital signature rests on the hardness of forging a signature without the private signing key.
   * Knowing the public key does **not** allow an attacker to compute a valid signature for a new message (assuming the underlying scheme – e.g., RSA, ECDSA – is secure).
   
3. **Integrity and authenticity of the stored key**
   * The verification code implicitly *trusts* the key it reads.  If the file can be overwritten by an unprivileged user or by a compromised process, the attacker can replace the legitimate public key with his own public key.
   * After replacement, any binary signed with the attacker‑controlled private key will verify successfully, because the verifier now trusts the attacker’s public key.
   * This is analogous to a **trusted‑anchor substitution** attack.

4. **Typical protection mechanisms**
   * **Filesystem permissions** – the key file should be readable by the verification routine but writable only by a privileged account (e.g., root).  Public readability (world‑readable) is acceptable as long as write permission is denied to untrusted users.
   * **Signed key bundles** – the key file itself can be signed by a higher‑level authority (e.g., a root CA).  The verifier checks the signature of the key bundle before using the contained public key.
   * **Secure storage** – some platforms keep trusted certificates in a protected keystore that cannot be altered without proper authorization.

5. **Edge cases**
   * If the implementation stores **private keys** (used for signing) in a publicly readable location, confidentiality is broken and anyone can sign arbitrary malware – a catastrophic failure.
   * If the implementation stores a **certificate revocation list (CRL)** or a **trusted‑root store** in a writable location, an attacker could delete revocation entries, effectively re‑enabling previously revoked malicious keys.

## Conclusion
Storing the *public verification key* in a world‑readable file is **not inherently insecure**; public keys are meant to be distributed.  The security risk arises from the **possibility of modification** of that file.  Protecting the integrity of the key material (write‑only for privileged users, signing the key file, or using a protected keystore) is essential; otherwise an attacker can subvert the signature‑checking mechanism and allow malicious code to run.
