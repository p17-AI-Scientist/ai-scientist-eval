# Problem 2E: Example of EtM Construction Failure

## Message Space

For this example, we consider a restricted message space where all messages are 2 blocks long. Each block is of size n bits, where n is the block size of the underlying block cipher.

## Components

1. **CBC-mode Encryption**:
   - Key: k
   - Encryption algorithm: Enc_{CBC}(k, m)
   - Decryption algorithm: Dec_{CBC}(k, c)

2. **CBC-MAC**:
   - Key: k (same as the encryption key)
   - MAC algorithm: MAC_{CBC}(k, m)

## EtM Construction

1. **Encryption**:
   - Encrypt the plaintext m using CBC-mode encryption to get the ciphertext c = Enc_{CBC}(k, m).
   - Compute the MAC tag t = MAC_{CBC}(k, c) on the ciphertext c.
   - The final ciphertext is (c, t).

2. **Decryption**:
   - Verify the MAC tag t on the ciphertext c using the verification algorithm Vfy_{CBC}(k, c, t).
   - If the verification fails, output \bot.
   - If the verification succeeds, decrypt the ciphertext c using the decryption algorithm Dec_{CBC}(k, c) to get the plaintext m.

## Attacks and Adversarial Advantages

1. **Confidentiality Attack**:
   - An adversary can choose two plaintexts m_0 and m_1 of its choice.
   - The adversary submits m_0 and m_1 to the encryption oracle and receives the encryption of m_b as (c, t).
   - The adversary can compute the MAC tag t' = MAC_{CBC}(k, c) on the ciphertext c using the same key k.
   - If t' = t, the adversary knows that m_b = m_0; otherwise, it knows that m_b = m_1.
   - This allows the adversary to distinguish between the encryptions of m_0 and m_1, thus breaking the confidentiality of the EtM construction.

2. **Integrity Attack**:
   - An adversary can forge a valid ciphertext (c^*, t^*) for a plaintext m^* it has not queried before.
   - The adversary chooses a plaintext m^* and computes the ciphertext c^* = Enc_{CBC}(k, m^*).
   - The adversary computes the MAC tag t^* = MAC_{CBC}(k, c^*) on the ciphertext c^* using the same key k.
   - The adversary submits the ciphertext (c^*, t^*) to the decryption oracle.
   - If the decryption succeeds, the adversary knows that (c^*, t^*) is a valid ciphertext for m^*.
   - This allows the adversary to forge a valid ciphertext, thus breaking the integrity of the EtM construction.

## Conclusion

The EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. In this example, we showed that the EtM construction fails to achieve both confidentiality and integrity. The adversary can distinguish between the encryptions of two chosen plaintexts and forge valid ciphertexts, thus breaking the security of the EtM construction.
