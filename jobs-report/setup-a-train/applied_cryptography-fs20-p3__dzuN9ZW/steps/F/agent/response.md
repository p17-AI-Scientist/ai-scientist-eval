

### Question F

To secure the protocol with a minimally invasive modification, the developer should **replace textbook RSA with a standardized secure padding scheme, specifically RSA-OAEP (Optimal Asymmetric Encryption Padding)**, and remove the truncation step.

**Modified Protocol Steps:**
1. The client still generates a random 1024-bit value $R$.
2. Instead of computing $C = R^e \bmod N$, the client computes $C \leftarrow \text{RSA-OAEP}_{pk}(R)$.
3. The client transmits $C$ to the server.
4. The server computes $R \leftarrow \text{RSA-OAEP}_{sk}(C)$. If the OAEP decoding fails (due to malformed padding or tampering), the server aborts the session.
5. The server derives the session key as $K = \text{SHA-256}(R)$. The truncation step is no longer needed because OAEP securely handles inputs of arbitrary length and guarantees that the decoded output exactly matches the padded input.

**Security Rationale:**
- **Breaks Algebraic Malleability:** Textbook RSA is multiplicatively homomorphic ($\text{Enc}(m_1)\cdot\text{Enc}(m_2) \equiv \text{Enc}(m_1m_2) \pmod N$), which enabled the bit-shifting attack in Question E. RSA-OAFP randomizes encryption using a cryptographic hash function and a random seed. The internal structure prevents an attacker from crafting a ciphertext that decrypts to a predictable or related plaintext.
- **Built-in Ciphertext Integrity:** OAEP includes a strict padding format check. Any modification to $C$ (such as multiplying by $(2^t)^e$) will corrupt the OAEP structure, causing the decryption to fail verification and be rejected outright. This prevents the server from deriving a weak or known key from tampered ciphertexts.
- **Achieves IND-CCA Security:** Secure padding schemes like OAEP are provably IND-CCA secure under the Random Oracle Model. This directly addresses the developer's flawed assumption that post-processing the plaintext (truncation + hashing) can compensate for a deterministic encryption primitive. By using a probabilistic, integrity-verified encryption algorithm, the protocol inherits semantic security without requiring architectural overhauls.

This drop-in replacement maintains the client-server handshake structure and preserves the developer's intended key derivation pipeline while eliminating the fundamental cryptographic weakness.