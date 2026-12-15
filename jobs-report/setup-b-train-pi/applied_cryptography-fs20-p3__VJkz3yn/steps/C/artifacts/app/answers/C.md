# Answer to Question C

## Deterministic encryption and IND‑CCA security

Assume a public‑key encryption scheme \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) where the encryption algorithm \(\mathsf{Enc}\) is **deterministic**: for a given public key \(\mathsf{pk}\) and a plaintext \(m\) the ciphertext \(c\) is uniquely defined, i.e.
\[
\mathsf{Enc}(\mathsf{pk},m) = c \quad\text{and this value does not depend on any random coins.}
\]
We show that such a scheme cannot satisfy the IND‑CCA definition, even for a trivial adversary.

### Attack construction

Let \(\mathcal{A}\) be an adversary that participates in the IND‑CCA game for \(\Pi\). The adversary proceeds as follows:
1. **Setup** – receives the public key \(\mathsf{pk}\) from the challenger.
2. **Choose messages** – outputs two distinct messages \(m_0 \neq m_1\) (any two messages of the same length are sufficient).
3. **Challenge** – the challenger returns the challenge ciphertext
   \[c^* = \mathsf{Enc}(\mathsf{pk}, m_b)\] for a hidden bit \(b\in\{0,1\}\).
4. **Distinguish** – because encryption is deterministic, \(\mathcal{A}\) can compute the encryption of both candidate messages on its own:
   \[c_0 = \mathsf{Enc}(\mathsf{pk}, m_0),\qquad c_1 = \mathsf{Enc}(\mathsf{pk}, m_1).\]
   Exactly one of these two values equals the received challenge ciphertext \(c^*\). The adversary outputs \(b' = 0\) if \(c^* = c_0\) and \(b' = 1\) otherwise.

Since the encryption function is deterministic, the equality test is always correct, and therefore
\[
\Pr[b' = b] = 1.
\]
Consequently the adversary’s advantage is
\[
\operatorname{Adv}^{\mathsf{IND	ext{-}CCA}}_{\Pi}(\mathcal{A}) = |1 - 1/2| = 1/2,
\]
which is *non‑negligible* (indeed maximal). This violates the IND‑CCA security definition for any security parameter \(\lambda\).

### Why decryption queries are irrelevant

The above attack does not even need to use the decryption oracle; it works with zero decryption queries (\(q_d = 0\)). Therefore deterministic encryption fails to be IND‑CCA secure under the strongest definition (IND‑CCA1, IND‑CCA2) and also fails the weaker IND‑CPA notion, because indistinguishability already breaks with only the public key.

### Formal conclusion

A PKE scheme with deterministic encryption allows an adversary to compute the exact ciphertext of any plaintext and compare it with the challenge ciphertext. This yields a perfect distinguishing strategy, giving advantage \(1/2\). Hence **any deterministic public‑key encryption scheme cannot be IND‑CCA secure** (nor IND‑CPA secure). Randomized encryption (or a deterministic scheme that hides the message space, e.g., via a trapdoor permutation with a random padding) is a necessary condition for IND‑CCA security.
