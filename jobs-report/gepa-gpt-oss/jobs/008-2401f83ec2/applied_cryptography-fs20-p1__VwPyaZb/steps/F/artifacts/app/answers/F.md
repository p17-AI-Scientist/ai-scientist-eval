# Question F – High‑level security argument for the Carter‑Wegman MAC

The MAC construction is
\[
\text{Tag}(K_1, K_2, N, M) \;=\; F(K_1, N) \;+\; H(K_2, M),
\]
where
* $F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}$ is a pseudorandom function (PRF),
* $H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}$ is an $\epsilon$‑difference‑unpredictable hash function (DUHF),
* $+$ is a group operation on $\mathcal{T}$ and $-$ its inverse.
The verifier checks that a received tag $T$ satisfies
\[
T \stackrel{?}{=} F(K_1, N) \;+\; H(K_2, M).
\]
We argue why the scheme is **strongly unforgeable** by splitting the adversary’s forgery attempt into two exhaustive cases.

---
## Notation and adversarial model
* The adversary $\mathcal{A}$ receives the secret keys $(K_1,K_2)$.
* $\mathcal{A}$ may query a **Tag oracle** on any pair $(N,M)$, but the oracle enforces the usual nonce‑freshness rule: the same nonce $N$ cannot be queried twice.
* After at most $q$ queries, $\mathcal{A}$ outputs a forgery $(N^*,M^*,T^*)$.
* A forgery is successful if $T^* = F(K_1,N^*)+H(K_2,M^*)$ and the pair $(N^*,M^*)$ was **not** among the queried pairs.

---
## Case I – Fresh nonce ( $N^*$ never queried )
If $N^*$ does not appear among the Tag‑oracle queries, then $F(K_1,N^*)$ is independent of everything the adversary has seen because $F$ is a PRF:
* From the adversary’s point of view, the value $F(K_1,N^*)$ is computationally indistinguishable from a uniform random element of $\mathcal{T}$.
* $H(K_2,M^*)$ is also independent of the tag queries (the adversary never sees $H$ directly, only through the sum).  Even if $M^*$ was previously queried with a different nonce, the DUHF guarantees that the difference $H(K_2,M^*)-H(K_2,M)$ is unpredictable up to $\epsilon$.
Hence the tag that the adversary must output is the sum of a uniform random element (the PRF output) and a value that it knows nothing about.  The best it can do is guess the correct sum, which succeeds with probability $1/|\mathcal{T}|$ (negligible for a sufficiently large tag space).  Formally, we can construct a reduction $\mathcal{B}$ that distinguishes the PRF from random: if $F$ were replaced by a truly random function, the forgery probability is exactly $1/|\mathcal{T}|$; any advantage beyond this would imply a non‑negligible PRF distinguishing advantage.
Thus, for a fresh nonce the forgery probability is bounded by
\[
\Pr[\text{forge in Case I}] \leq \Adv^{\text{PRF}}_{F}(\mathcal{B}) + \frac{1}{|\mathcal{T}|}.
\]

---
## Case II – Re‑used nonce ( $N^*$ was queried before )
Suppose $N^*$ equals some nonce $N_i$ that appeared in a Tag query together with a message $M_i$.  The adversary therefore knows
\[
T_i = F(K_1,N_i) + H(K_2,M_i).
\]
To succeed, it must output a pair $(M^*,T^*)$ such that
\[
T^* = F(K_1,N_i) + H(K_2,M^*) \quad\text{and}\quad (N_i,M^*) \neq (N_i,M_i).
\]
Subtracting the known equation yields the *difference* condition
\[
T^* - T_i = H(K_2,M^*) - H(K_2,M_i).
\]
The left‑hand side is under the adversary’s control (it can choose $T^*$), but the right‑hand side is exactly the **difference** of two DUHF evaluations on distinct messages.  By definition of an $\epsilon$‑DUHF,
\[
\Pr_{K_2}\big[ H(K_2,M^*) - H(K_2,M_i) = \delta \big] \le \epsilon
\]
for any fixed difference $\delta$.  Therefore, even after seeing $T_i$, the probability that the adversary can pick a $\delta$ that matches the DUHF difference is at most $\epsilon$.
If the adversary tries to guess $M^*$, it has to guess a message whose DUHF difference equals the chosen $\delta$; the DUHF bound caps this probability by $\epsilon$, regardless of the PRF value (which cancels out in the subtraction).
Consequently,
\[
\Pr[\text{forge in Case II}] \leq \epsilon.
\]
Any larger success probability would allow us to construct a distinguisher for the DUHF that violates the $\epsilon$‑difference‑unpredictability property.

---
## Combining the two cases
The overall forging advantage of any PPT adversary $\mathcal{A}$ is the sum of the two mutually exclusive events:
\[
\Adv^{\text{SUF}}_{\Pi}(\mathcal{A}) \;=\; \Pr[\text{Case I}] + \Pr[\text{Case II}]
\;\le\; \Adv^{\text{PRF}}_{F}(\mathcal{B}) + \frac{1}{|\mathcal{T}|} + \epsilon.
\]
All terms are negligible for a secure PRF, a large tag space, and a small $\epsilon$ (e.g., $\epsilon = 2^{-n}$).  Hence the Carter‑Wegman MAC is strongly unforgeable.

---
## Intuition recap
* **Fresh nonce**: security reduces to the pseudorandomness of $F$ – the tag contains an unpredictable PRF output that the adversary cannot predict.
* **Repeated nonce**: the PRF component cancels, leaving the adversary to predict the *difference* of two DUHF outputs, which is bounded by $\epsilon$.
Thus both avenues for forging are blocked, giving us a secure nonce‑based MAC.
