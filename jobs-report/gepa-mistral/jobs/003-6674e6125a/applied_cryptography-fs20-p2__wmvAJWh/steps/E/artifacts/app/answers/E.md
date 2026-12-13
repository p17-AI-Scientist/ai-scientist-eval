### Example Involving CBC-Mode Encryption and CBC-MAC

**Message Space:**
For this example, we consider a restricted message space where all messages are exactly 128 bits long. This restriction simplifies the demonstration of the vulnerabilities in the EtM construction.

**Symmetric Encryption Scheme:**
We use the CBC-mode encryption scheme for symmetric encryption. The CBC-mode encryption scheme takes a plaintext message and encrypts it using a secret key and an initialization vector (IV). The encryption process is as follows:
1. Split the plaintext message into 128-bit blocks.
2. XOR the first block with the IV.
3. Encrypt the result using the secret key.
4. For each subsequent block, XOR it with the previous ciphertext block and encrypt the result using the secret key.

**MAC Scheme:**
We use the CBC-MAC scheme for message authentication. The CBC-MAC scheme takes a plaintext message and authenticates it using a secret key. The authentication process is as follows:
1. Split the plaintext message into 128-bit blocks.
2. Encrypt each block using the secret key, chaining the ciphertext blocks together.
3. The final ciphertext block is the MAC tag.

**EtM Construction:**
In the EtM construction, the plaintext message is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme. Both the ciphertext and the MAC tag are sent to the recipient.

**Vulnerabilities in the EtM Construction:**

1. **Confidentiality:**
   - **Attack:** An adversary can exploit the fact that the same key is used for both encryption and authentication. The adversary can choose a plaintext message, encrypt it using the symmetric encryption scheme, and then authenticate the ciphertext using the MAC scheme. By observing the MAC tag, the adversary can gain information about the plaintext message.
   - **Adversarial Advantage:** The adversary can distinguish between the encryptions of two different plaintexts of their choice, even with access to an encryption oracle. This violates the IND-CPA security notion.

2. **Integrity:**
   - **Attack:** An adversary can exploit the fact that the same key is used for both encryption and authentication. The adversary can choose a ciphertext, modify it, and then compute the MAC tag for the modified ciphertext using the MAC scheme. By observing the MAC tag, the adversary can determine whether the modification was detected.
   - **Adversarial Advantage:** The adversary can forge a valid MAC tag for a new ciphertext, even with access to a MAC oracle. This violates the INT-CTXT security notion.

**Conclusion:**
The EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. The example demonstrates that the EtM construction fails to achieve both confidentiality and integrity in the restricted message space considered.