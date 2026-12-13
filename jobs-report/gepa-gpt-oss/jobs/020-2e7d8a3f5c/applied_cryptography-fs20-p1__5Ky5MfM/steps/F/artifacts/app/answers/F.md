# Problem 1 – Question F

**Carter‑Wegman MAC**

The scheme uses two independent keys \(K_1\) and \(K_2\) and a nonce \(N\in\mathcal{N}\).  The tag for a message \(M\) is
\[
\tau \;=\; F(K_1, N) \;+\; H(K_2, M) ,
\]
where
* \(F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}\) is a pseudorandom function (PRF),
* \(H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}\) is an \(\epsilon\)-difference‑unpredictable hash function (DUHF), and
* \(+\) and its inverse \(-\) are the group operations on the tag space \(\mathcal{T}\).
The verification algorithm recomputes the same expression and checks equality.

We argue informally why an adversary \(\mathcal{A}\) that obtains tags for chosen pairs \((N_i,M_i)\) cannot forge a new valid pair with non‑negligible probability.  The analysis splits into the two natural cases.

---

## Case (i): Fresh nonce

The adversary outputs a forgery \((N^*,M^*,\tau^*)\) with a nonce \(N^*\) that **never** appeared in any Tag query.

* From the adversary’s view, the value \(F(K_1,N^*)\) is independent of all previously seen tags because the PRF guarantees that for a new input the output is computationally indistinguishable from a uniform random element of \(\mathcal{T}\).  Hence we can replace \(F(K_1,N^*)\) by a uniformly random group element \(U\) without noticeably affecting the adversary’s advantage.
* The tag equation that must hold for a successful forgery is
  \[\tau^* = U + H(K_2,M^*).\]
  The term \(H(K_2,M^*)\) is fixed once \(M^*\) is chosen; the only unknown is the random \(U\).
* Because \(U\) is uniform, the probability that the adversary guesses the exact value needed to satisfy the equation is exactly \(1/|\mathcal{T}|\), which is negligible for a properly sized tag space (e.g., \(2^{n}\) for an \(n\)-bit group).

Thus a forgery with a fresh nonce reduces to guessing a fresh PRF output, which is negligible.

---

## Case (ii): Re‑used nonce

Now the adversary’s forgery uses a nonce \(N^*\) that **has** been queried before; assume the adversary queried the oracle on \((N^*,M')\) and received tag
\[\tau' = F(K_1,N^*) + H(K_2,M').\]
The forgery is \((N^*,M^*,\tau^*)\) with \(M^* \neq M'\) (otherwise it would be a trivial replay).  The verification condition is
\[\tau^* = F(K_1,N^*) + H(K_2,M^*).\]
Subtracting the known tag \(\tau'\) from both sides eliminates the unknown PRF term:
\[\tau^* - \tau' = H(K_2,M^*) - H(K_2,M').\]
All quantities on the left‑hand side are known to the adversary (they can compute \(\tau^* - \tau'\) from the forgery and the oracle response).  Therefore a successful forgery would give the adversary a **difference** \(\delta = H(K_2,M^*) - H(K_2,M')\) that equals a value it chose.

The security of \(H\) as an \(\epsilon\)-DUHF tells us that for any distinct messages \(M^*,M'\) and any concrete difference \(\delta\), the probability (over the random key \(K_2\)) that the equality holds is at most \(\epsilon\).  Consequently, even after seeing the tag for \((N^*,M')\), the adversary’s chance of finding a second message \(M^*\) whose hash difference matches the required \(\delta\) is bounded by \(\epsilon\).

Hence, for a reused nonce the advantage of forging is at most the DUHF‑difference bound \(\epsilon\).

---

## Overall advantage

Combining the two cases, the forging advantage of any PPT adversary \(\mathcal{A}\) against the Carter‑Wegman construction satisfies
\[
\mathsf{Adv}^{\text{SUF}}_{\text{CW}}(\mathcal{A}) \;\le\; \frac{1}{|\mathcal{T}|}\;+\; \epsilon \;+\; \mathsf{Adv}^{\text{PRF}}_{F}(\mathcal{B}),
\]
where \(\mathcal{B}\) is the PRF‑distinguishing adversary that uses \(\mathcal{A}\) as a sub‑routine (as in the standard PRF‑to‑MAC reduction).  When \(F\) is a secure PRF, \(\epsilon\) is negligible, and \(|\mathcal{T}|\) is exponential, the overall advantage is negligible, proving the MAC is secure.

---

*Thus, with a fresh nonce the security relies on the PRF’s pseudorandomness, and with a reused nonce it relies on the \(\epsilon\)-difference‑unpredictability of the hash function.  Both conditions together give a strongly unforgeable nonce‑based MAC.*
