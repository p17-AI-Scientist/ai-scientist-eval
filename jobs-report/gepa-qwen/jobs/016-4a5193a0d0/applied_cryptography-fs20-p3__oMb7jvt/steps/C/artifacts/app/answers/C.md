# Problem 3 — Question C: Deterministic Encryption Cannot Be IND-CCA Secure

## Claim

A public-key encryption (PKE) scheme $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ in which the encryption algorithm $\mathsf{Enc}$ is **deterministic** cannot be IND-CCA (indeed, cannot even be IND-CPA) secure.

## Proof

We show that there exists a straightforward adversary $\mathcal{A}$ that wins the IND-CCA2 game against any deterministic PKE scheme with probability $1$, thereby achieving a non-negligible advantage.

### Determinism Property

By definition, $\mathsf{Enc}$ is deterministic if for every public key $\mathsf{pk}$ and every message $m \in \mathcal{M}$, the encryption function returns the same ciphertext on every invocation. Formally, there is no internal randomness: for all $\mathsf{pk}$ and $m$,

$$\mathsf{Enc}(\mathsf{pk}, m) = c \quad \text{(always the same } c\text{).}$$

### The Adversary's Attack

We construct an adversary $\mathcal{A}$ that breaks IND-CCA2 security with overwhelming advantage:

**Phase 0 — Receive Public Key:**
1. $\mathcal{A}$ receives $\mathsf{pk}$ from the challenger. No action is needed.

**Phase 1 — First Query Phase:**
2. $\mathcal{A}$ makes no decryption oracle queries (none are needed).

**Challenge Phase:**
3. $\mathcal{A}$ chooses any two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length and submits them to the challenger.

4. The challenger selects $b \xleftarrow{\$} \{0, 1\}$ and computes $c^* = \mathsf{Enc}(\mathsf{pk}, m_b)$. The ciphertext $c^*$ is sent to $\mathcal{A}$.

**Phase 2 — Second Query Phase (and Guess):**
5. $\mathcal{A}$ independently computes both possible encryptions of the challenge messages:

   $$c_0 = \mathsf{Enc}(\mathsf{pk}, m_0) \quad \text{and} \quad c_1 = \mathsf{Enc}(\mathsf{pk}, m_1).$$

6. Because $\mathsf{Enc}$ is deterministic, $c_0$ and $c_1$ are exactly the same values that the challenger would produce. The adversary then compares:

   - If $c_0 = c^*$, output $b' = 0$.
   - If $c_1 = c^*$, output $b' = 1$.

   (Since $m_0 \neq m_1$ and encryption is deterministic, $c_0 \neq c_1$, so exactly one of the two equalities can hold.)

**Correctness of the Attack:**

By the determinism of $\mathsf{Enc}$, we have:

$$c^* = \mathsf{Enc}(\mathsf{pk}, m_b) = c_b,$$

so the adversary's comparison always succeeds, and $\Pr[b' = b] = 1$.

### Advantage Calculation

The adversary's advantage in the IND-CCA2 game is:

$$\mathbf{Adv}_{\Pi}^{\text{ind-cca2}}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}.$$

Since $\frac{1}{2}$ is a constant and therefore **non-negligible** in the security parameter $\lambda$, the adversary $\mathcal{A}$ has broken the IND-CCA2 security of $\Pi$.

### Why the Decryption Oracle Is Irrelevant

Note that this attack does **not** rely on the decryption oracle at all. The adversary can break IND-CPA security (which has no oracle access whatsoever) using the same strategy. Since IND-CCA2 is a strictly stronger notion than IND-CPA (it gives the adversary strictly more power), a scheme that fails the weaker notion must also fail the stronger one. Thus, deterministic encryption schemes are insecure under both IND-CPA and IND-CCA.

## Conclusion

A deterministic PKE scheme cannot be IND-CCA secure because the adversary can simply re-encrypt both challenge messages using the public key and compare the results with the challenge ciphertext to determine which message was encrypted. This trivial attack yields advantage $\frac{1}{2}$, which violates the requirement that the advantage be negligible for any secure scheme.

To achieve any meaningful indistinguishability guarantee, $\mathsf{Enc}$ must be **randomized** — it must incorporate fresh randomness on each encryption so that the same message encrypts to different ciphertexts, preventing the adversary from distinguishing encryptions by replaying the encryption function.
