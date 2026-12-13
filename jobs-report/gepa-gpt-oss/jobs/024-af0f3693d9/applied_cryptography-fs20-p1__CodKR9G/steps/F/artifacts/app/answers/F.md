# Problem 1 – Question F

**Carter‑Wegman MAC construction**

- Let \(F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}\) be a PRF (the “polynomial‑time pseudorandom function”).
- Let \(H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}\) be an \(\epsilon\)-difference‑unpredictable hash function (\(\epsilon\)-DUHF).
- The MAC on a message \(M \in \mathcal{M}\) with a public nonce \(N \in \mathcal{N}\) is
\[\tau = \text{Tag}_{K_1,K_2}(N,M) \;:=\; F(K_1,N) + H(K_2,M),\]
  where “+” is the group operation on \(\mathcal{T}\) (e.g., addition modulo \(|\mathcal{T}|\)).
- Verification checks that the received tag equals the recomputed sum.

We argue informally why this MAC is **strongly unforgeable** under the standard nonce‑based chosen‑message model.
The adversary \(\mathcal{A}\) obtains tags on up to \(q\) queries \((N_i, M_i)\).  Afterwards it must output a forgery \((N^*, M^*, \tau^*)\) such that the verification succeeds and the triple was not previously returned by the oracle.
The analysis splits into two exhaustive cases.

---

## Case (i): Fresh nonce – \(N^*\) not among the queried nonces
If the forged nonce has never been queried, the value \(F(K_1,N^*)\) is *independent* of everything the adversary has seen.
Because \(F\) is a PRF, its output on a new input is computationally indistinguishable from a uniform random element of \(\mathcal{T}\), even given the transcript of previous PRF evaluations.
Consequently, for any fixed \(M^*\) the tag seen by the verifier is
\[\tau^* = F(K_1,N^*) + H(K_2,M^*).\]
From the adversary’s point of view \(F(K_1,N^*)\) looks random, and the only way to guess the correct \(\tau^*\) is to guess the random PRF value.
Thus the probability of a successful forgery in this case is at most \(1/|\mathcal{T}|\) (the chance of guessing the random group element), which is negligible for a suitably large tag space.  Any additional advantage would contradict the PRF security of \(F\).

---

## Case (ii): Reused nonce – \(N^* = N_j\) for some queried \(N_j\)
Here the adversary has already seen
\[\tau_j = F(K_1,N_j) + H(K_2,M_j)\]
for the same nonce \(N_j\) but possibly a *different* message \(M_j\).
Because the nonce is fixed, the PRF term \(F(K_1,N_j)\) is the same in every tag that uses this nonce.  Rearranging the forgery equation we obtain
\[\tau^* - \tau_j = H(K_2,M^*) - H(K_2,M_j).\]
All terms involving the PRF cancel, leaving an equality that depends *only* on the DUHF outputs.
The adversary’s goal is therefore to produce a pair \((M^*,M_j)\) such that the *difference* of their hash values equals a target value \(\delta = \tau^* - \tau_j\).
By definition of an \(\epsilon\)-DUHF, for any non‑zero \(\delta\) and any distinct messages \(M^*,M_j\) we have
\[\Pr_{K_2}[H(K_2,M^*) - H(K_2,M_j) = \delta] \le \epsilon.\]
Thus, even after seeing the hash value \(H(K_2,M_j)\) via the tag, the adversary’s probability of correctly guessing a message \(M^*\) that yields the required difference is bounded by \(\epsilon\).
If the target difference \(\delta = 0\) the adversary would need to find a collision:
\[H(K_2,M^*) = H(K_2,M_j).\]
Collision resistance follows from the DUHF definition (taking \(\delta = 0\) yields the same bound \(\epsilon\)).  Hence the success probability in the reused‑nonce case is at most \(\epsilon\).

---

## Combining the two cases
Let \(q\) be the number of tag queries.  The overall forging advantage of any PPT adversary is bounded by
\[\mathrm{Adv}^{\text{SUF}}_{\Pi}(\mathcal{A}) \le \underbrace{\frac{q+1}{|\mathcal{T}|}}_{\text{fresh‑nonce (PRF) bound}} \;+\; \underbrace{\epsilon}_{\text{reused‑nonce (DUHF) bound}} \;+\; \mathrm{Adv}^{\text{PRF}}_{F},\]
where \(\mathrm{Adv}^{\text{PRF}}_{F}\) is the (negligible) distinguishing advantage against the PRF.  Since both \(1/|\mathcal{T}|\) and \(\epsilon\) are negligible, the Carter‑Wegman construction inherits strong unforgeability.

---

### High‑level intuition
* **Fresh nonce** ⇒ the PRF output is a fresh, unpredictable mask; the adversary can only guess it.
* **Repeated nonce** ⇒ the mask cancels, and the adversary is left with the problem of predicting the *difference* of two DUHF outputs, which by definition is hard (bounded by \(\epsilon\)).
Thus, regardless of whether the adversary re‑uses a nonce or not, forging a valid tag without the secret keys is computationally infeasible.

---

**Conclusion** – The Carter‑Wegman MAC that tags messages as \(F(K_1,N) + H(K_2,M)\) is secure because any successful forgery would either break the PRF security (fresh‑nonce case) or break the \(\epsilon\)-DUHF property (reused‑nonce case).  With appropriate choices of \(F\) and \(H\) these probabilities are negligible, yielding a strongly unforgeable nonce‑based MAC.
