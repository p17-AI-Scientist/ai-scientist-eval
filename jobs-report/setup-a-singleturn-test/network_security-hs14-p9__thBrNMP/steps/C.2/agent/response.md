

### Answer to Question C.2

**Yes, this is a security risk.**

**Justification:**

1. **Nature of the Keys:** The keys used to *verify* code signatures in asymmetric cryptography are **public keys**. By design, public keys are intended to be distributed openly so that anyone can authenticate a signed payload. Therefore, confidentiality is not a concern, and read-access alone does not violate security.

2. **Integrity is the Critical Security Property:** While public keys do not need to be secret, they must be **integrity-protected**. They act as trust anchors; if the system relies on a public key that has been altered, the verification process will faithfully validate whatever the attacker intends.

3. **Key Substitution Attack:** If the implementation stores these verification keys in standard, publicly readable files without strict access controls or tamper-evidence, an attacker with write access (or network/administrative privileges allowing file replacement) can substitute the legitimate public key with their own. The attacker can then sign their malicious code using their corresponding private key. When the verification routine executes, it reads the attacker's public key, successfully verifies the attacker's signature, and erroneously grants the malware trusted status.

4. **Conclusion:** Storing trust anchors in unprotected, publicly accessible locations breaks the integrity requirement of the verification chain. To be secure, verification keys must be stored in tamper-proof, integrity-validated storage (e.g., OS-level secure certificate stores or read-only system partitions) rather than in plain, publicly readable files.