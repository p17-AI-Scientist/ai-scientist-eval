# Question C – Deterministic Encryption and IND‑CCA

A public‑key encryption scheme \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) is **deterministic** if, for a given public key \(\mathsf{pk}\) and a plaintext \(m\), the encryption algorithm always returns the same ciphertext:
\[
\mathsf{Enc}(\mathsf{pk},m;r_1)=\mathsf{Enc}(\mathsf{pk},m;r_2)\quad\text{for all randomness values } r_1,r_2.
\]
In other words, \(\mathsf{Enc}\) ignores its randomness input.

## Why such a scheme cannot be IND‑CCA secure

Consider the IND‑CCA game described in Question B.  The adversary \(\mathcal{A}\) receives the public key \(\mathsf{pk}\) and is allowed to query a decryption oracle both before and after the challenge.

Because encryption is deterministic, the adversary can proceed as follows:

1. **Choose two distinct messages** \(m_0, m_1\) (the same pair that will be submitted as a challenge).
2. **Compute the corresponding ciphertexts locally** (the adversary can call \(\mathsf{Enc}(\mathsf{pk},\cdot)\) itself – the encryption algorithm is part of the public specification and runs in polynomial time).  Thus the adversary obtains
   \[c_0 = \mathsf{Enc}(\mathsf{pk},m_0),\qquad c_1 = \mathsf{Enc}(\mathsf{pk},m_1).\]
3. **Submit \(m_0,m_1\) as the challenge.**  The challenger picks a random bit \(b\) and returns the challenge ciphertext \(c^* = \mathsf{Enc}(\mathsf{pk},m_b)\).
4. Since encryption is deterministic, \(c^*\) must be exactly one of the two ciphertexts already computed: \(c^* = c_0\) if \(b=0\) and \(c^* = c_1\) if \(b=1\).
5. The adversary simply **compares** \(c^*\) with its locally computed values and outputs \(b' = 0\) if \(c^* = c_0\) and \(b' = 1\) otherwise.

The adversary never even needs to use the decryption oracle; it wins the game with probability 1.  Consequently
\[
\mathsf{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) =\big|1-\tfrac12\big| = \tfrac12,
\]
which is a non‑negligible advantage.  Therefore the scheme **fails** the IND‑CCA definition.

### Formal conclusion
If \(\mathsf{Enc}\) is deterministic, an adversary can deterministically compute the ciphertext of any candidate plaintext.  In the IND‑CCA experiment the challenge ciphertext is uniquely determined by the challenge bit, so the adversary can recover the bit by a trivial equality test.  Hence **no deterministic public‑key encryption scheme can be IND‑CCA secure** (it also cannot satisfy the weaker IND‑CPA notion for the same reason).
