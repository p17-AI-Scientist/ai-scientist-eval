## Example of EtM Construction Failure with Shared Key

**Message Space:**
For this example, we consider a restricted message space where all messages are 128-bit blocks. This allows us to use CBC-mode encryption and CBC-MAC with a single key.

**Setup:**
1. **Key Generation:**
   - Generate a single key $k$ for both the symmetric encryption scheme and the MAC scheme.
2. **Encryption:**
   - Use CBC-mode encryption with key $k$ to encrypt the plaintext.
   - Use CBC-MAC with the same key $k$ to compute the MAC tag on the plaintext.
3. **Decryption:**
   - Decrypt the ciphertext using CBC-mode decryption with key $k$.
   - Verify the MAC tag using CBC-MAC with key $k$.

**Example Attack:**

1. **Confidentiality Failure:**
   - Consider an adversary $\mathcal{A}$ who has access to an encryption oracle using the EtM construction with a shared key.
   - The adversary can choose two plaintexts $m_0$ and $m_1$ of their choice and obtain their encryptions $c_0$ and $c_1$.
   - Since the same key is used for both encryption and MAC computation, the adversary can observe that the MAC tags for $c_0$ and $c_1$ are computed using the same key.
   - The adversary can then use the MAC tags to distinguish between the encryptions of $m_0$ and $m_1$, violating the IND-CPA security notion.
   - The adversary's advantage in distinguishing between the encryptions is significant, demonstrating that the EtM construction fails to provide confidentiality when the same key is used.

2. **Integrity Failure:**
   - Consider an adversary $\mathcal{A}$ who has access to an encryption oracle using the EtM construction with a shared key.
   - The adversary can obtain the encryption $c$ and MAC tag $t$ for a plaintext $m$ of their choice.
   - The adversary can then modify the ciphertext $c$ to $c'$ and compute the MAC tag $t'$ for $c'$ using the same key $k$.
   - Since the same key is used for both encryption and MAC computation, the adversary can compute $t'$ without knowledge of the secret key.
   - The adversary can then submit $(c', t')$ to the decryption oracle, which will accept it as a valid ciphertext, violating the INT-CTXT security notion.
   - The adversary's probability of successfully forging a valid ciphertext is significant, demonstrating that the EtM construction fails to provide integrity when the same key is used.

**Conclusion:**
The EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. The example demonstrates that both confidentiality and integrity can be compromised when a shared key is used, as the adversary can exploit the relationship between the encryption and MAC computation to distinguish between encryptions and forge ciphertexts.