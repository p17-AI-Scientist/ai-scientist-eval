

No, this is not a security risk.

**Justification:**

1.  **Asymmetric Cryptography:** Code signing relies on asymmetric cryptography (Public Key Infrastructure). This system uses a pair of mathematically linked keys: a **Private Key** and a **Public Key**.
2.  **Role of Verification Keys:** The signature-checking code uses the **Public Key** to verify (check) the authenticity of the digital signature. The mathematical verification process $V(pk, \sigma, m)$ requires the Public Key ($pk$).
3.  **Non-Secret Nature:** The fundamental property of a Public Key is that it is **not secret**. It is explicitly designed to be publicly distributed so that anyone can verify signatures created by the corresponding Private Key.
4.  **Conclusion:** Storing the keys used for verification (Public Keys) in publicly readable files does not compromise the system. An attacker reading these files cannot forge signatures or bypass the verification process, as that would require the secret Private Key. A security risk would only exist if the **Private Keys** (used for signing) were stored in publicly accessible locations.