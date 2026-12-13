## Generic Security in Authenticated Encryption

**Definition:**
Generic security in the context of authenticated encryption refers to the security guarantees that an encryption scheme provides without relying on any specific properties of the underlying data or the context in which it is used. It ensures that the scheme is secure against a wide range of attacks, regardless of the specific plaintexts or ciphertexts involved. Generic security is often achieved through rigorous mathematical proofs and well-defined security models.

**Key Aspects:**
1. **Indistinguishability under Chosen Plaintext Attacks (IND-CPA):** The scheme should be secure against an adversary who can choose plaintexts to be encrypted and then try to distinguish between the encryptions of these plaintexts.
2. **Integrity of Ciphertexts (INT-CTXT):** The scheme should ensure that an adversary cannot generate a valid ciphertext that decrypts to a meaningful plaintext without knowledge of the secret key.
3. **Composition:** The scheme should be secure when composed with other cryptographic primitives, ensuring that the overall system remains secure.

## Why E&M is Not Generically Secure

**Description:**
The Encrypt-and-Mac (E&M) composition involves encrypting the plaintext using a symmetric encryption scheme and then computing a MAC tag on the plaintext. Both the ciphertext and the MAC tag are sent. While this approach provides both confidentiality and integrity, it does not achieve generic security for several reasons.

**Reasons:**
1. **Lack of Confidentiality for MAC Tag:** In the E&M composition, the MAC tag is computed on the plaintext, which means that the plaintext is exposed to the MAC algorithm. This can potentially leak information about the plaintext, especially if the MAC algorithm is not carefully designed.
2. **Vulnerability to Chosen Ciphertext Attacks (CCA):** The E&M composition is vulnerable to chosen ciphertext attacks. An adversary can modify the ciphertext and observe the decryption process to gain information about the plaintext or the secret key. This is because the MAC tag is computed on the plaintext, not the ciphertext, making it easier for an adversary to manipulate the ciphertext without detection.
3. **Insecure Composition:** The E&M composition does not ensure that the encryption and MAC algorithms are securely composed. This can lead to security vulnerabilities, such as the ability for an adversary to forge ciphertexts or decrypt ciphertexts without knowledge of the secret key.

**Example Attack:**
Consider an adversary who has access to an encryption oracle and a decryption oracle. The adversary can choose a plaintext $m$ and obtain its encryption $c = Enc(k_E, m)$ and MAC tag $t = Tag(k_M, m)$. The adversary can then modify the ciphertext $c$ to $c'$ and observe the decryption process. If the decryption process fails to verify the MAC tag on the modified ciphertext, the adversary can gain information about the plaintext or the secret key. This demonstrates that the E&M composition is not generically secure.