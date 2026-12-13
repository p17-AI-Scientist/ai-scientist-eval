# Problem 3, Question C — Deterministic Encryption is Not IND-CCA Secure

## Answer

A public-key encryption scheme \(\Pi = (\text{KGen}, \text{Enc}, \text{Dec})\) in which the encryption algorithm **\(\text{Enc}\) is deterministic** cannot satisfy IND-CCA security. The reason is straightforward: the IND-CCA adversary can trivially identify which of the two challenge messages was encrypted, by encrypting each candidate message itself and comparing with the challenge ciphertext.

### The Attack

Let \(\mathcal{A}\) be an IND-CCA adversary. We construct \(\mathcal{A}\) as follows:

1. **Phase 1 (Setup):** The adversary receives \(pk\) from the challenger.

2. **Phase 2 (Challenge):** The adversary outputs two messages \(m_0, m_1 \in \mathcal{M}_{pk}\) of equal length.

3. The challenger selects a random bit \(b \xleftarrow{\$} \{0, 1\}\), computes \(c^* \leftarrow \text{Enc}_{pk}(m_b)\), and returns \(c^*\) to \(\mathcal{A}\).

4. **Phase 3 (Post-challenge queries):** Since \(\text{Enc}\) is deterministic and uses only the public key \(pk\) (which \(\mathcal{A}\) already possesses), \(\mathcal{A}\) can locally compute:

   \[
   c_0 \;=\; \text{Enc}_{pk}(m_0) \qquad\text{and}\qquad c_1 \;=\; \text{Enc}_{pk}(m_1).
   \]

   Because \(\text{Enc}\) is deterministic, these values are fixed — encrypting the same message always yields the same ciphertext. In particular,

   \[
   c^* \;=\; \text{Enc}_{pk}(m_b) \;=\; \begin{cases}
   c_0 & \text{if } b = 0, \\
   c_1 & \text{if } b = 1.
   \end{cases}
   \]

5. **Guess:** \(\mathcal{A}\) simply compares \(c^*\) to \(c_0\) and \(c_1\):

   - If \(c^* = c_0\), output \(b' = 0\).
   - If \(c^* = c_1\), output \(b' = 1\).

   (If neither matches — which cannot happen under correct determinism — \(\mathcal{A}\) can guess arbitrarily.)

### Advantage

The adversary \(\mathcal{A}\) wins the IND-CCA game with **probability 1**:

\[
\Pr[b' = b] \;=\; 1,
\]

since the comparison always correctly identifies \(b\). The advantage is therefore:

\[
\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) \;=\; \Bigl|\,1 \;-\; \tfrac{1}{2}\Bigr| \;=\; \frac{1}{2},
\]

which is the maximum possible advantage (and certainly not negligible).

### Conclusion

No deterministic PKE scheme can be IND-CCA secure (or even IND-CPA secure, by the same argument without using any decryption oracle queries). IND-CCA security **requires** that encryption be probabilistic — that is, \(\text{Enc}\) must use fresh randomness on every invocation so that encrypting the same message twice yields independent, indistinguishable ciphertexts. This is why all practical encryption schemes (RSAES-OAEP, ElGamal, etc.) are inherently randomized.
