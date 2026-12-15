# Problem 1 – Question F

**Carter‑Wegman MAC.**
The construction uses two independent secret keys $K_1\in\mathcal{K}_1$ and $K_2\in\mathcal{K}_2$.  For a nonce $N\in\mathcal{N}$ and a message $M\in\mathcal{M}$ the tag is
\[
T = F(K_1, N) \; + \; H(K_2, M)
\]
where $+$ is the group operation on the tag space $\mathcal{T}$ (e.g., addition modulo $|\mathcal{T}|$).  Verification recomputes the same expression and accepts iff the tags are equal.

We argue informally why an adversary $\mathcal{A}$ that receives tags on at most $q$ $(M,N)$‑pairs cannot forge a valid tag with non‑negligible probability.  The analysis naturally splits into two mutually exclusive cases.

---

## Case (i): Fresh‑nonce forgery
The adversary outputs a forgery $(M^*,N^*,T^*)$ where the nonce $N^*$ has never been used in any Tag query.

* **PRF part.**  Because $N^*$ is fresh, the value $F(K_1,N^*)$ is independent of all tags that $\mathcal{A}$ has seen.  By the PRF security of $F$, the distribution of $F(K_1,N^*)$ (over a random $K_1$) is indistinguishable from a uniform random element of $\mathcal{T}$, up to the PRF advantage $\epsilon_{\text{PRF}}$.  Hence, from $\mathcal{A}$’s point of view the term $F(K_1,N^*)$ is a secret random mask.

* **DUHF part.**  The second term $H(K_2,M^*)$ is a deterministic function of the secret key $K_2$ and the message.  Even if $\mathcal{A}$ has seen many pairs $(M_i, H(K_2,M_i))$, the definition of an $\epsilon$‑DUHF guarantees that for any two distinct messages $m_1\neq m_2$ the difference $H(K_2,m_1)-H(K_2,m_2)$ is uniformly unpredictable: for every $\delta\in\mathcal{T}$
\[
\Pr_{K_2}[\,H(K_2,m_1)-H(K_2,m_2)=\delta\,]\le \epsilon.
\]
Thus, given the already‑known value $H(K_2,M_i)$, the probability that $\mathcal{A}$ can guess the exact value of $H(K_2,M^*)$ is at most $\epsilon$ (plus the negligible $1/|\mathcal{T}|$ trivial guess).

* **Putting the two together.**  To produce a correct tag the adversary must output a $T^*$ such that
\[
T^* = F(K_1,N^*) + H(K_2,M^*)\; .
\]
Even if it guesses $H(K_2,M^*)$ correctly (probability $\le \epsilon$), it still has to guess the independent random mask $F(K_1,N^*)$, which succeeds with probability $1/|\mathcal{T}|$.  Therefore the overall success probability in this case is bounded by
\[
\Pr[\text{forge with fresh nonce}] \le \epsilon_{\text{PRF}} + \epsilon + \frac{1}{|\mathcal{T}|}.
\]
Both $\epsilon_{\text{PRF}}$ and $\epsilon$ are negligible, and $1/|\mathcal{T}|$ is negligible for a suitably large tag space, giving negligible advantage.

---

## Case (ii): Replay of a previously used nonce
Now the adversary outputs a forgery $(M^*,N^*,T^*)$ where the nonce $N^*$ coincides with a nonce $N_i$ that appeared in one of its Tag queries.  Let the corresponding honest tag be
\[
T_i = F(K_1,N_i) + H(K_2,M_i).
\]
Because the nonce is the same, the PRF part cancels when we look at the *difference* between the forged tag and the previously observed tag:
\[
T^* - T_i = \bigl(H(K_2,M^*) - H(K_2,M_i)\bigr).
\]
Thus the adversary’s task reduces to producing a value $\delta$ that equals the difference of the two universal‑hash outputs.  By the $\epsilon$‑DUHF definition, for any distinct messages $M^* \neq M_i$ the probability (over the random key $K_2$) that this difference equals a value chosen by the adversary is at most $\epsilon$.  Consequently,
\[
\Pr[\text{forge with reused nonce}] \le \epsilon.
\]
If the adversary tries to reuse the *exact* previously observed pair $(M_i,N_i,T_i)$, the verification algorithm will reject because the MAC definition requires a *new* tag for a new message (strong unforgeability).  Hence only the above difference‑guessing attack is relevant, and it is bounded by $\epsilon$.

---

## High‑level conclusion
* When the nonce is fresh, security follows from the PRF’s pseudorandomness (the mask $F(K_1,N)$ is unpredictable) together with the DUHF bound on the hash part.
* When the nonce has been used before, the PRF component cancels out, leaving the attacker to predict the difference of two DUHF outputs, which is limited by the $\epsilon$‑DUHF property.

In both cases the forgery probability is bounded by a negligible function of the security parameter (the PRF advantage plus $\epsilon$ plus the trivial $1/|\mathcal{T}|$ term).  Therefore the Carter‑Wegman construction yields a strongly unforgeable nonce‑based MAC.
