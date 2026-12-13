# Problem 1 – Question F

**Why the Carter‑Wegman MAC is secure**

The tag is `T = F(K1,N) + H(K2,M)` where `+` is a group operation on the tag space \(\mathcal{T}\).

We consider two exhaustive cases for a forgery \((N^*,M^*,T^*)\) that was not returned by the tagging oracle.

---

### Case (i): fresh nonce (\(N^*\) never appeared in any oracle query)
- The value \(F(K_1,N^*)\) is independent of the adversary’s view.  By the PRF security definition it is computationally indistinguishable from a uniform random element of \(\mathcal{T}\).
- The verification equation is
  \[ T^* = F(K_1,N^*) + H(K_2,M^*) \]
  which can be rearranged to
  \[ F(K_1,N^*) = T^* - H(K_2,M^*) . \]
  The right‑hand side is a concrete value that the adversary can choose (once it fixes \(T^*\) it knows the whole expression).  Because \(F(K_1,N^*)\) is uniform, the probability that it equals that chosen value is exactly \(1/|\mathcal{T}|\), i.e. negligible.  Hence the forgery advantage in this case is bounded by the PRF distinguishing advantage plus a negligible term \(1/|\mathcal{T}|\).

---

### Case (ii): reused nonce (\(N^*\) equals a nonce \(N\) that was used in a previous tag query)
- Suppose the adversary queried the oracle on \((N,M_1)\) and received the tag
  \[ T_1 = F(K_1,N) + H(K_2,M_1) . \]
- To forge a new pair with the same nonce, it must output \((N,M_2,T_2)\) such that
  \[ T_2 = F(K_1,N) + H(K_2,M_2) . \]
- Subtracting the known tag gives
  \[ T_2 - T_1 = H(K_2,M_2) - H(K_2,M_1) . \]
  The left‑hand side is under the adversary’s control, so forging reduces to predicting the *difference*
  \[ \Delta = H(K_2,M_2) - H(K_2,M_1) \] for two distinct messages \(M_1 \neq M_2\).
- By the definition of an \(\varepsilon\)-difference‑unpredictable hash function, for any fixed \(\Delta\) we have
  \[ \Pr_{K_2}[ H(K_2,M_2) - H(K_2,M_1) = \Delta ] \le \varepsilon . \]
  Therefore the probability that the adversary can produce a valid tag for the reused nonce is at most \(\varepsilon\) (plus the negligible PRF term if it tries to tamper with the \(F\) component).

---

### Conclusion
Any successful forgery either breaks the PRF security of \(F\) (case i) or succeeds in predicting a bounded‑probability difference of the \(\varepsilon\)-DUHF \(H\) (case ii).  Consequently the Carter‑Wegman MAC is strongly unforgeable with advantage at most the PRF advantage of \(F\) plus \(\varepsilon\) (and a negligible \(1/|\mathcal{T}|\) term).