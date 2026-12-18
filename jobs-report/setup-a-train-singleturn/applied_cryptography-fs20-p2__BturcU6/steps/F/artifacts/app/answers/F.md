To address the issues arising in the EtM example where the same key is used for both encryption and MAC, a Key Derivation Function (KDF) can be employed to derive two distinct keys from a single master key. Here's how this can be done:

1. **Key Derivation**: Use a KDF to generate two separate keys, one for the encryption scheme and one for the MAC scheme. The KDF takes the master key and a distinguishable context (such as a label or nonce) as input to produce the derived keys. For example:
   - \( K_E \leftarrow \text{KDF}(K, \text{"EncryptionKey"}) \)
   - \( K_M \leftarrow \text{KDF}(K, \text{"MACKey"}) \)

2. **Usage in EtM**: Use \( K_E \) for the encryption scheme and \( K_M \) for the MAC scheme in the EtM construction. This ensures that the keys used for encryption and MAC are cryptographically distinct, even if they are derived from the same master key.

By using a KDF in this manner, the potential vulnerabilities identified in the EtM example are mitigated. The derived keys \( K_E \) and \( K_M \) are independent, preventing the attacks that exploit the use of a single key for both purposes. This approach maintains the generic security of the EtM construction while addressing the specific issues that arise when the same key is used for both encryption and MAC.
