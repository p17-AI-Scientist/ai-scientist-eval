# Problem 1 – Question A

**Claim.**  Let \(F:\{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be a pseudorandom function.  Define a MAC by
\[
\text{Tag}(K,M) = F(K,M)\,,\qquad K \in \{0,1\}^k,\; M\in\mathcal{X}.
\]
Then the MAC is *strongly* unforgeable (in the model where the adversary does **not** have a verification oracle).  Moreover, for any MAC adversary \(A\) that makes at most \(q\) tag queries, there exists a PRF distinguisher \(B\) such that
\[
\Adv^{\text{SUF}}_{\text{MAC}}(A) \;\le\; \Adv^{\text{PRF}}_{F}(B) \;+\; \frac{1}{|\mathcal{T}|}\,.
\]
The reduction incurs only a negligible additive term that comes from the random‑function case.

---

## Proof Sketch

### 1. Game‑hop definition
We consider two games.

*Game 0 (real MAC).*
The challenger chooses a random key \(K\gets\{0,1\}^k\).  For each tag query \(M_i\) made by \(A\) it returns \(\tau_i = F(K,M_i)\).  After at most \(q\) queries, \(A\) outputs a pair \((M^*,\tau^*)\).  \(A\) wins if \(M^*\) was **not** among the queried messages and \(\tau^* = F(K,M^*)\).

*Game 1 (random function).*
The challenger chooses a random function \(R:\mathcal{X}\rightarrow\mathcal{T}\) (i.e. a uniformly random table).  Tag queries are answered with \(\tau_i = R(M_i)\).  The win condition for \(A\) is the same as in Game 0.

The only difference between the two games is the oracle used to answer tag queries: a PRF in Game 0, a truly random function in Game 1.

### 2. Reduction to a PRF distinguisher
Construct a PRF adversary \(B\) that uses \(A\) as a sub‑routine.

*Input to \(B\):* an oracle \(\mathcal{O}\) that is either \(F(K,\cdot)\) for a secret key \(K\) (the PRF case) or a random function \(R\) (the random case).

*Simulation:* \(B\) runs \(A\). Whenever \(A\) makes a tag query \(M\), \(B\) forwards it to \(\mathcal{O}\) and returns the answer to \(A\).  After the query phase \(A\) outputs \((M^*,\tau^*)\).  \(B\) now obtains the oracle’s value on \(M^*\) (by another call to \(\mathcal{O}\)).  If \(\tau^* = \mathcal{O}(M^*)\) then \(B\) outputs **1** (guessing that the oracle is the PRF); otherwise it outputs **0**.

*Analysis:*
- If \(\mathcal{O}=F(K,\cdot)\) (the PRF world), the simulation is **identical** to Game 0.  Hence \(B\) outputs 1 exactly when \(A\) forges, so
  \[\Pr[B\text{ outputs }1\mid \text{PRF}] = \Adv^{\text{SUF}}_{\text{MAC}}(A).\]
- If \(\mathcal{O}=R\) (the random‑function world), the simulation is Game 1.  For any fixed set of \(q\) queries the values \(R(M_i)\) are independent uniform elements of \(\mathcal{T}\).  The adversary’s guess \((M^*,\tau^*)\) must use a **new** message \(M^*\notin\{M_i\}\).  Since \(R(M^*)\) is uniform and independent of everything seen, the probability that \(\tau^* = R(M^*)\) is exactly \(1/|\mathcal{T}|\).  Therefore
  \[\Pr[B\text{ outputs }1\mid \text{RF}] = \frac{1}{|\mathcal{T}|}.\]

Consequently the distinguishing advantage of \(B\) is
\[
\Adv^{\text{PRF}}_{F}(B) = \Big|\Pr[B=1\mid \text{PRF}] - \Pr[B=1\mid \text{RF}]\Big|
= \Adv^{\text{SUF}}_{\text{MAC}}(A) - \frac{1}{|\mathcal{T}|}.
\]
Rearranging yields the promised bound.

### 3. Strong unforgeability
The MAC is deterministic: for any fixed key \(K\) there is **exactly one** tag for a given message.  Thus a forged pair \((M,\tau)\) with \(M\) already queried can never be *new* unless the tag differs from the unique correct value, which would immediately be detected as an invalid MAC.  Because the adversary never receives a verification oracle, the only way to win is to output a new message‑tag pair, which is precisely the standard (weak) unforgeability condition.  Hence the reduction above also establishes *strong* unforgeability.

---

## Concrete Security Bound
Let \(A\) be any MAC adversary that makes at most \(q\) tag queries and succeeds with probability \(\epsilon = \Adv^{\text{SUF}}_{\text{MAC}}(A)\).  Then there exists a PRF distinguisher \(B\) that makes at most \(q+1\) oracle calls and satisfies
\[
\epsilon \;\le\; \Adv^{\text{PRF}}_{F}(B) \;+\; \frac{1}{|\mathcal{T}|}.
\]
If the tag space is \(\mathcal{T}=\{0,1\}^n\) then the additive term is \(2^{-n}\).

Thus, under the standard PRF assumption (i.e. \(\Adv^{\text{PRF}}_{F}(B)\) is negligible), the MAC obtained by the simple construction is strongly unforgeable.

---

*The proof follows the usual PRF‑to‑MAC reduction pattern and makes explicit the only source of loss: the one‑shot random‑guess probability \(1/|\mathcal{T}|\) when the oracle happens to be a truly random function.*
