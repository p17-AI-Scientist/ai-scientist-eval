

# Question F: Addressing Key Reuse with a Key Derivation Function

## The Core Issue
The issues arising in the EtM example (Question E) stem from the violation of a fundamental assumption in the generic composition of Authenticated Encryption: **Key Independence**. 

The generic security proof for EtM (Question D) assumes that the encryption scheme $\Pi_E$ and the MAC scheme $\Pi_M$ are instantiated with independent, random keys $k_E$ and $k_M$. In the example provided, using the same key $k$ for both the CBC encryption and CBC-MAC components allowed the adversary to exploit relationships between the two primitives (specifically, the differential properties of the block cipher under the shared key), thereby breaking both confidentiality and integrity.

## The Solution: Key Derivation Function (KDF)
A Key Derivation Function (KDF) can be used to address this issue by deriving cryptographically independent sub-keys from a single master key.

### Mechanism
Instead of using the master key $k$ directly for both components, the system derives two distinct keys using a KDF (modeled as a pseudorandom function) and domain separation parameters:
1.  **Derive Encryption Key:** $k_E \leftarrow \text{KDF}(k, \text{"encryption"})$
2.  **Derive MAC Key:** $k_M \leftarrow \text{KDF}(k, \text{"mac"})$

### Why This Works
1.  **Restoring Independence:** A secure KDF ensures that the derived keys $k_E$ and $k_M$ are computationally indistinguishable from uniformly random and independent of each other, even if the master key $k$ is partially known or reused elsewhere. This satisfies the "independent keys" assumption required for the generic security proof of EtM.
2.  **Breaking Cross-Protocol Links:** The attack in Question E relied on the adversary's ability to link the operations of the encryption and MAC schemes because they shared the same key material. By using distinct derived keys, the adversary cannot exploit the algebraic or differential relationships between the encryption and MAC inputs that existed under the shared key $k$.
3.  **Domain Separation:** The distinct labels ("encryption" vs. "mac") ensure that even if the KDF is used for other purposes, the keys generated for these specific schemes remain unique and non-interchangeable.

In summary, using a KDF decouples the key usage, ensuring that the security of the encryption and integrity of the MAC are evaluated independently, thus restoring the generic security of the EtM construction.