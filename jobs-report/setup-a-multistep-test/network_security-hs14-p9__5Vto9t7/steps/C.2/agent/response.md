

No, this is not a security risk.

**Justification:**

1.  **Asymmetric Cryptography:** Code signing relies on public-key cryptography (asymmetric encryption). This system utilizes a mathematically linked key pair: a **private key** and a **public key**.
2.  **Roles of the Keys:**
    *   The **Private Key** is kept strictly secret by the signer. It is used to generate the digital signature.
    *   The **Public Key** is distributed to verify the signature. It allows any user or system to confirm that the code was signed by the holder of the private key and has not been altered.
3.  **Nature of Verification Keys:** The question specifies that the implementation stores the keys used to *check* (verify) the signatures. These are the **public keys**.
4.  **Security Principle:** The security of a digital signature scheme depends entirely on the secrecy of the *private* key. It is computationally infeasible to derive the private key from the public key or to forge a signature without the private key, even if the public key is known. By definition, public keys are intended for public distribution.
5.  **Conclusion:** Storing public verification keys in publicly readable files is standard practice and poses no security risk. An attacker who reads these files can verify legitimate signatures but cannot forge malicious ones or bypass the verification process.