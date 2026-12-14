# Question F – Security of the Carter‑Wegman MAC

The construction:

- Let \(F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}\) be a **pseudorandom function** (PRF) with output in the group \(\mathcal{T}\).
- Let \(H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}\) be an **\(\epsilon\)-difference unpredictable hash function** (\(\epsilon\)-DUHF).
- The MAC tag for a nonce \(N\) and a message \(M\) under the master key \(K = (K_1,K_2)\) is
  \[
  \text{Tag}(K,N,M) \;=\; F(K_1,N) \;+\; H(K_2,M)\,,
  \]
  where \(+\) is the group operation on \(\mathcal{T}\) and \(-\) its inverse.

We argue that an adversary \(\mathcal{A}\) that makes polynomially many tag‑oracle queries cannot produce a valid forgery except with negligible probability.  The analysis splits naturally into the two cases required by the exam question.

---

## Prerequisites

1. **PRF security of \(F\).**
   For any PPT distinguisher \(\mathcal{D}\), the probability of distinguishing the oracle \(x \mapsto F(K_1,x)\) from a truly random function \(\mathcal{R}\!:\!\mathcal{N}\to\mathcal{T}\) is negligible.

2. **\(\epsilon\)-DUHF property of \(H\).**
   For any two distinct messages \(m_1 \neq m_2\) and any \(\delta \in \mathcal{T}\),
   \[
   \Pr_{K_2}[ H(K_2,m_1) - H(K_2,m_2) = \delta ] \le \epsilon.
   \]
   In particular, for a *new* message \(m\) that the adversary has never queried, the value \(H(K_2,m)\) is **almost uniformly random** from the adversary’s point of view, up to an additive \(\epsilon\) bias.

3. **Group structure.**
   The operation \(+\) is associative, has an inverse \(-\), and the map \(x \mapsto a + x\) is a bijection for any fixed \(a\in\mathcal{T}\).  Hence the distribution of a sum of two independent random group elements is the convolution of their distributions; if one summand is uniform (or "almost" uniform) the sum is also uniform (or "almost" uniform).

---

## Security Argument

### Case (i): Forgery with a *fresh* nonce \(N^{*}\)

The adversary outputs a triple \((N^{*},M^{*},T^{*})\) where \(N^{*}\) was never supplied to the Tag oracle.

1. **Replace \(F\) by a truly random function.**
   By PRF security, any distinguishing advantage between the real world and a hybrid where the oracle returns a random value \(R_{N}=\mathcal{R}(N)\) is negligible.  We therefore analyze the hybrid.

2. **View the tag as a sum of two independent values.**
   In the hybrid the tag is
   \[
   T = R_{N} + H(K_2,M).
   \]
   The random value \(R_{N}\) is independent of the adversary’s view (the random function never queried at \(N^{*}\)).  Consequently \(R_{N^{*}}\) is uniformly distributed over \(\mathcal{T}\) and independent of everything else.

3. **Condition on the adversary’s view of \(H\).**
   The adversary may have queried \(H\) on many messages \(M_1,\dots,M_q\).  For each queried message the value \(H(K_2,M_i)\) is known to the adversary.  For the *new* message \(M^{*}\) the DUHF property ensures that, even conditioned on all queries made so far, the distribution of \(H(K_2,M^{*})\) differs from uniform by at most \(\epsilon\).  Formally,
   \[
   \Pr[H(K_2,M^{*}) = x \mid \text{previous queries}] \le \frac{1}{|\mathcal{T}|} + \epsilon \quad \forall x\in\mathcal{T}.
   \]

4. **Probability of a correct forgery.**
   The adversary succeeds iff
   \[
   T^{*} = R_{N^{*}} + H(K_2,M^{*}).
   \]
   Since \(R_{N^{*}}\) is uniform and independent, the value \(T^{*} - H(K_2,M^{*})\) is a uniformly random group element.  The adversary cannot influence \(R_{N^{*}}\); the only way to hit the required equality is by guessing the correct value of \(R_{N^{*}}\), which succeeds with probability \(1/|\mathcal{T}|\).  Taking the DUHF bias into account, the total success probability is bounded by
   \[
   \Pr[\text{forge}] \le \frac{1}{|\mathcal{T}|} + \epsilon + \text{negl}(\lambda).
   \]
   For any polynomial‑size \(\mathcal{T}\) the term \(1/|\mathcal{T}|\) is negligible; thus the forgery advantage is at most \(\epsilon\) plus a negligible PRF term.

### Case (ii): Forgery re‑using a *previously queried* nonce \(N^{*}\)

Now the adversary outputs \((N^{*},M^{*},T^{*})\) where \(N^{*}\) appeared in a prior Tag query with some message \(M_{i}\) and tag \(T_{i}=F(K_1,N^{*})+H(K_2,M_{i})\).

1. **Observe the known component.**
   The adversary already knows the value \(F(K_1,N^{*})\) implicitly because it can compute it as
   \[
   F(K_1,N^{*}) = T_{i} - H(K_2,M_{i}).
   \]
   The subtraction uses the group operation inverse.  Hence the adversary has *exact* knowledge of the PRF output for the reused nonce.

2. **Forge reduces to forging the DUHF.**
   To produce a valid tag for a *different* message \(M^{*}\neq M_{i}\) the adversary must output
   \[
   T^{*} = F(K_1,N^{*}) + H(K_2,M^{*}) = (T_{i}-H(K_2,M_{i})) + H(K_2,M^{*}).
   \]
   Rearranging gives the condition
   \[
   H(K_2,M^{*}) - H(K_2,M_{i}) = T^{*} - T_{i}.
   \]
   The right‑hand side is a value the adversary can compute; it plays the role of a *target difference* \(\delta\) in the DUHF definition.

3. **Apply the \(\epsilon\)-DUHF bound.**
   Because \(M^{*}\neq M_{i}\), the DUHF property yields
   \[
   \Pr_{K_2}\big[ H(K_2,M^{*}) - H(K_2,M_{i}) = \delta \big] \le \epsilon,
   \]
   where \(\delta = T^{*} - T_{i}\) is fixed by the adversary.  Hence the probability that the adversary can find a pair \((M^{*},T^{*})\) satisfying the equality is at most \(\epsilon\).

4. **No PRF advantage needed.**
   The PRF term does not appear because the PRF value for the reused nonce is known exactly; the only secret remaining is the hash output difference, which is bounded by \(\epsilon\).

Thus, any successful forgery with a reused nonce would break the \(\epsilon\)-DUHF property.

---

## Overall Security Bound

Combining the two cases, the adversary’s overall forging advantage is
\[
\Adv_{\text{MAC}}(\mathcal{A}) \le \epsilon \; + \; \text{negl}(\lambda),
\]
where the negligible term comes from the PRF security reduction (case i) and the DUHF bound (case ii).  If the underlying PRF is secure and the hash is an \(\epsilon\)-DUHF with negligible \(\epsilon\), the Carter‑Wegman MAC is **strongly unforgeable** under chosen‑message attacks with nonces.

---

## Intuition Summary

* **Fresh‑nonce forgery**: the tag is the sum of an unknown uniform PRF output and a nearly‑uniform DUHF output.  The adversary’s best strategy is a random guess, giving at most \(1/|\mathcal{T}|\) plus the DUHF bias \(\epsilon\).
* **Re‑used nonce forgery**: the PRF part cancels out, leaving the adversary to predict the *difference* of two hash outputs for distinct messages, which the \(\epsilon\)-DUHF definition limits to \(\epsilon\).

Consequently, the MAC inherits security from both components, and the construction is secure in the standard sense.

---

*The answer is written in Markdown with LaTeX for mathematical notation, as required.*