

**Question F**

The failure of the EtM construction in Question E arises because the generic security proof for EtM assumes that the symmetric encryption scheme and the MAC scheme are instantiated with independent keys. When a single key $K$ is shared between CBC-mode encryption and CBC-MAC, the two algorithms become structurally correlated. An adversary can exploit this correlation to construct ciphertexts that simultaneously leak plaintext information (breaking IND-CPA) and produce valid MAC tags without knowing the key (breaking INT-CTXT).

A Key Derivation Function (KDF) resolves this by deterministically generating cryptographically independent subkeys from a single master key while enforcing domain separation. The construction proceeds as follows:
$$K_E \leftarrow \text{KDF}(K_{\text{master}}, \text{"enc"})$$
$$K_M \leftarrow \text{KDF}(K_{\text{master}}, \text{"mac"})$$
where $\text{KDF}$ is a secure pseudorandom function (e.g., HMAC-KDF or HKDF) and the second arguments are distinct domain separation tags.

This approach addresses the vulnerabilities in three rigorous ways:
1. **Pseudorandom Independence:** By definition of a secure KDF, $K_E$ and $K_M$ are computationally indistinguishable from independent, uniformly random strings. Any efficient adversary attempting to exploit a mathematical relationship between $K_E$ and $K_M$ would effectively be breaking the pseudorandomness of the KDF, which is infeasible under standard assumptions.
2. **Restores Generic Security Premises:** The EtM generic composition proof (Question D) reduces the AE security advantage to the sum of the IND-CPA advantage of the encryption scheme and the INT-CTXT advantage of the MAC scheme, both under independent-key assumptions. A secure KDF satisfies this premise, allowing the reduction to hold and guaranteeing that $\text{Adv}_{\text{AE}}^{\text{IND-CPA/INT-CTXT}} \leq \text{Adv}_{\text{ENC}}^{\text{IND-CPA}} + \text{Adv}_{\text{MAC}}^{\text{INT-CTXT}}$.
3. **Eliminates Cross-Mode Algebraic Attacks:** In the CBC-CBC setting, key reuse causes the block cipher invocations in encryption and MAC to share the same key schedule, enabling linear or differential relationships across the two modes. Domain-separated keys decouple these operations, preventing the adversary from crafting block modifications that propagate predictably through both the decryption and verification pipelines. This simultaneously restores confidentiality and integrity guarantees.

Thus, replacing key reuse with a secure, domain-separated KDF is the standard cryptographic practice to achieve generic security in composed authenticated encryption schemes like EtM.