# Problem 1 – Question F

## Carter‑Wegman MAC with a PRF and an \(\epsilon\)-DUHF
Recall the construction:
* Keys: \(K_1\in\mathcal{K}_1\) for the PRF \(F:\mathcal{K}_1\times\mathcal{N}\rightarrow\mathcal{T}\) and \(K_2\in\mathcal{K}_2\) for the keyed hash \(H:\mathcal{K}_2\times\mathcal{M}\rightarrow\mathcal{T}\).
* Tag generation on a *fresh* nonce \(N\in\mathcal{N}\) and a message \(M\in\mathcal{M}\):
\[\text{Tag}_{K_1,K_2}(N,M) \;=\; F(K_1, N)\;+\; H(K_2, M)\] 
  where “\(+\)” is the group operation on the tag space \(\mathcal{T}\) (e.g. XOR or addition modulo a prime).
* Verification recomputes the same expression and checks equality.

We argue informally why the scheme is **strongly unforgeable** under the standard nonce‑based model.  The adversary \(\mathcal{A}\) receives a Tag oracle that, on each query \((N,M)\) with a *fresh* nonce \(N\), returns \(F(K_1,N)+H(K_2,M)\).  After at most \(q\) queries, \(\mathcal{A}\) outputs a candidate forgery \((N^*,M^*,T^*)\).  The security proof splits into two exhaustive cases.

---

### Case (i) – Fresh‑nonce forgery
The nonce \(N^*\) has never been supplied to the Tag oracle.

*Because the PRF output on an unseen input is computationally indistinguishable from a uniformly random element of \(\mathcal{T}\),* the value \(F(K_1,N^*)\) is essentially a fresh random mask unknown to \(\mathcal{A}\).  The tag equation the adversary must satisfy is
\[T^* = F(K_1,N^*) + H(K_2,M^*).\]
Even if the adversary knows \(H(K_2,M^*)\) (it could have queried the same message with a different nonce), the unknown random mask makes \(T^*\) uniformly random from \(\mathcal{A}\)’s view.  Consequently the probability that \(\mathcal{A}\) guesses the correct tag is at most \(1/|\mathcal{T}|\), which is negligible for a suitably large tag space.  Formally, we can construct a PRF distinguisher that replaces \(F(K_1,\cdot)\) with a truly random function; the success probability of \(\mathcal{A}\) in this game is exactly the random‑guess bound, and the difference between the real and random games is bounded by the PRF advantage of that distinguisher.

Thus any non‑negligible success in the fresh‑nonce case would break the PRF security.

---

### Case (ii) – Reused‑nonce forgery
Here \(N^*\) equals some nonce \(N_{i}\) that the adversary previously queried together with a (perhaps different) message \(M_i\).  The Tag oracle previously returned
\[T_i = F(K_1,N_i) + H(K_2,M_i).\]
The adversary now outputs a pair \((M^*,T^*)\) with the same nonce \(N_i\) and must satisfy
\[T^* = F(K_1,N_i) + H(K_2,M^*).\]
Subtracting the known tag \(T_i\) we obtain
\[T^* - T_i = H(K_2,M^*) - H(K_2,M_i).\]
All terms involving \(F\) cancel because the nonce is identical.  Hence the adversary’s task reduces to **producing a specific difference** \(\delta \stackrel{def}{=} T^* - T_i\) between two hash outputs on *distinct* messages.

The \(\epsilon\)-DUHF property guarantees that for any fixed \(\delta\) and any distinct \(m_1,m_2\),
\[\Pr_{K_2}[H(K_2,m_1)-H(K_2,m_2)=\delta] \le \epsilon.\]
Therefore, even after seeing the value \(H(K_2,M_i)\) (which is revealed implicitly via \(T_i\) together with the unknown \(F(K_1,N_i)\)), the probability that the adversary can correctly guess a value \(H(K_2,M^*)\) that yields the required difference is bounded by \(\epsilon\).  The adversary may try many guesses, but with at most \(q\) queries the union bound gives a total success probability of at most \(q\epsilon\) (or a similar negligible term depending on the exact game definition).

Hence a successful forgery with a reused nonce would break the \(\epsilon\)-DUHF property.

---

## Putting the two cases together
Let \(\operatorname{Adv}^{\text{SUF}}_{\Pi}(\mathcal{A})\) be the advantage of \(\mathcal{A}\) against the Carter‑Wegman MAC \(\Pi\).  Define an adversary \(B_{\text{PRF}}\) that uses \(\mathcal{A}\) as a sub‑routine and replaces the PRF with a random function; its advantage equals the difference between the success probabilities of \(\mathcal{A}\) in the real game and in the random‑function game.  By the PRF security of \(F\) we have
\[\operatorname{Adv}^{\text{PRF}}_{F}(B_{\text{PRF}}) \ge \big|\Pr[\text{fresh‑nonce win}] - \frac{1}{|\mathcal{T}|}\big|.\]
Similarly, define \(B_{\text{DUHF}}\) that uses \(\mathcal{A}\) to produce a reused‑nonce forgery; the DUHF guarantee bounds its advantage by \(\epsilon\).

Consequently the overall advantage satisfies the concrete bound
\[\operatorname{Adv}^{\text{SUF}}_{\Pi}(\mathcal{A}) \le \operatorname{Adv}^{\text{PRF}}_{F}(B_{\text{PRF}}) + \epsilon + \frac{1}{|\mathcal{T}|},\]
which is negligible when \(F\) is a secure PRF, \(\epsilon\) is negligible, and the tag space is exponential in the security parameter.

Therefore, the Carter‑Wegman MAC is strongly unforgeable: a forgery with a fresh nonce would break the PRF, while a forgery reusing a nonce would break the \(\epsilon\)-DUHF property.  Since both underlying primitives are assumed secure, the MAC inherits security.
