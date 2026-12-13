# Problem 3, Question C — Deterministic Encryption Cannot Be IND-CCA Secure

A public-key encryption (PKE) scheme in which $\text{Enc}$ is deterministic **cannot** satisfy IND-CCA security. The reason is a simple and devastatingly effective attack that the adversary can carry out even **without** using the decryption oracle at all — it breaks an even stronger notion (IND-CPA), and therefore trivially breaks IND-CCA as well.

---

## The Attack

Assume $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is a PKE scheme where encryption is **deterministic**, i.e., for every public key $pk$ and message $m$, the ciphertext is uniquely determined:

$$
\forall\, pk, m:\quad \text{Enc}_{pk}(m) \text{ is a fixed, unique value (no randomness involved).}
$$

The adversary $\mathcal{A}$ proceeds in the IND-CCA game as follows:

1. **Receive $pk$** from the challenger and set up.

2. **Choose two challenge messages.** Pick any two distinct messages of equal length, say $m_0, m_1 \in \mathcal{M}$, and send them to the challenger.

3. **Receive the challenge ciphertext.** The challenger returns $c^* \leftarrow \text{Enc}_{pk}(m_b)$, where $b \xleftarrow{\$} \{0, 1\}$.

4. **Compute and compare.** Using the public key (since $\text{Enc}$ is a public algorithm), the adversary computes:

   $$
   c_0 = \text{Enc}_{pk}(m_0) \quad \text{and} \quad c_1 = \text{Enc}_{pk}(m_1)
   $$

   Because encryption is deterministic, $c_0$ and $c_1$ are fixed and known to the adversary. The adversary then checks which of these equals $c^*$:

   - If $c^* = c_0$, output $b' = 0$.
   - If $c^* = c_1$, output $b' = 1$.

5. **Win with probability 1.** Since $c^* = \text{Enc}_{pk}(m_b)$ and encryption is deterministic, we are guaranteed that $c^*$ equals either $c_0$ (when $b = 0$) or $c_1$ (when $b = 1$). Therefore:

   $$
   \Pr[b' = b] = 1
   $$

   and the adversary's advantage is:

   $$
   \text{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cca}}(\lambda) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}
   $$

   which is **non-negligible**.

---

## Conclusion

Since the adversary wins with probability 1 (advantage = 1/2), a deterministic encryption scheme is **not** IND-CCA-secure. In fact, it is not even IND-CPA-secure, since this attack never uses the decryption oracle. The attack exploits the fact that deterministic encryption is **fully malleable** and **repeating**, allowing the adversary to verify which of the two challenge messages was encrypted by simply re-encrypting both candidates and comparing.

This is precisely why all practical public-key encryption schemes (e.g., RSA-OAEP, ElGamal, and lattice-based schemes) use **probabilistic** (randomized) encryption: the inclusion of fresh randomness at every encryption ensures that the same message produces different ciphertexts, preventing this trivial distinguishing attack.
