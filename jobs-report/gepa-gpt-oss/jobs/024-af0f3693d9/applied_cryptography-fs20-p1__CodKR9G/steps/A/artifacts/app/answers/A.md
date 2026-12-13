# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be a PRF.  Define a MAC with

* \(\text{KeyGen}(1^k)\) outputs a uniform \(K \in \{0,1\}^k\)
* \(\text{Tag}_K(M) = F(K,M)\)
* \(\text{Vrfy}_K(M,\tau) = 1\) iff \(\tau = F(K,M)\).

We show that the scheme is *strongly unforgeable* (SUF‑CMA) and give a concrete security reduction.

---

## 1. Reduction

Let \(\mathcal{A}\) be any MAC adversary that makes at most \(q\) tag queries and finally outputs a forgery \((M^*,\tau^*)\).  Its *strong‑forge* advantage is
\[
    \mathrm{Adv}_{\text{SUF}}^{\mathcal{A}} = \Pr\big[ \text{Vrfy}_K(M^*,\tau^*) = 1 \land (M^*,\tau^*) \notin \mathcal{Q}\big],
\]
where \(\mathcal{Q}\) is the multiset of query‑response pairs supplied to \(\mathcal{A}\).

We construct a PRF distinguisher \(\mathcal{B}\) that uses \(\mathcal{A}\) as a sub‑routine.

*Input to \(\mathcal{B}\):* an oracle \(\mathcal{O}\) which is either
  1. \(\mathcal{O}(M)=F(K,M)\) for a random secret \(K\) (the **real** world), or
  2. \(\mathcal{O}\) is a uniformly random function \(U:\mathcal{X}\to\mathcal{T}\) (the **ideal** world).

*Simulation of the MAC for \(\mathcal{A}\):*
  - Whenever \(\mathcal{A}\) asks for a tag on a message \(M\), \(\mathcal{B}\) returns \(\tau = \mathcal{O}(M)\) and records the pair \((M,\tau)\) in the list \(\mathcal{Q}\).
  - After at most \(q\) such queries, \(\mathcal{A}\) outputs a candidate \((M^*,\tau^*)\).  \(\mathcal{B}\) checks whether \((M^*,\tau^*)\) belongs to \(\mathcal{Q}\).  If it does, \(\mathcal{B}\) aborts and outputs **0** (guess “real”).  Otherwise, \(\mathcal{B}\) outputs **1** (guess “random”) with probability
    \[\mathbf{1}_{\tau^* = \mathcal{O}(M^*)}\] 
    i.e. it checks whether the forgery is *consistent* with the oracle.

Thus \(\mathcal{B}\) distinguishes the two worlds exactly when \(\mathcal{A}\) succeeds in a strong forgery.

---

## 2. Advantage analysis

Let \(W_{real}\) be the event that the oracle is the real PRF and \(W_{rand}\) the event that it is random.

*When the oracle is real* (event \(W_{real}\)) the view of \(\mathcal{A}\) is *identical* to the real MAC execution, therefore
\[
    \Pr[\mathcal{B}\text{ outputs }1 \mid W_{real}] = \Pr[\mathcal{A}\text{ produces a strong forgery}] = \mathrm{Adv}_{\text{SUF}}^{\mathcal{A}}.
\]

*When the oracle is random* (event \(W_{rand}\)) the tags returned to \(\mathcal{A}\) are independent uniform values in \(\mathcal{T}\).  After the \(q\) queries the set \(\mathcal{Q}\) consists of \(q\) distinct random pairs.  For any fresh pair \((M^*,\tau^*)\) the probability that it satisfies \(\tau^* = \mathcal{O}(M^*)\) is exactly \(1/|\mathcal{T}|\).  Moreover, the probability that \((M^*,\tau^*)\) coincides with an already‑seen pair is at most \(q/|\mathcal{T}|\) (union bound).  Hence
\[
    \Pr[\mathcal{B}\text{ outputs }1 \mid W_{rand}] \le \frac{1}{|\mathcal{T}|} + \frac{q}{|\mathcal{T}|} \le \frac{q+1}{|\mathcal{T}|}.
\]

The PRF distinguishing advantage of \(\mathcal{B}\) is
\[
    \mathrm{Adv}^{\mathcal{B}}_{\text{PRF}} = \big| \Pr[\mathcal{B}\text{ outputs }1 \mid W_{real}] - \Pr[\mathcal{B}\text{ outputs }1 \mid W_{rand}] \big|.
\]
Plugging the two probabilities gives
\[
    \mathrm{Adv}^{\mathcal{B}}_{\text{PRF}} \ge \mathrm{Adv}_{\text{SUF}}^{\mathcal{A}} - \frac{q+1}{|\mathcal{T}|}.
\]
Rearranging yields the concrete security bound
\[
    \boxed{\;\mathrm{Adv}_{\text{SUF}}^{\mathcal{A}} \le \mathrm{Adv}^{\mathcal{B}}_{\text{PRF}} + \frac{q+1}{|\mathcal{T}|}\; }.
\]
The term \((q+1)/|\mathcal{T}|\) is the *collision‑type* loss that any reduction from a MAC to a PRF must incur because the random‑function world gives the adversary at most a negligible chance of guessing a correct tag.

---

## 3. Strong‑unforgeability

The reduction above treats any output pair that was *already* returned by the tag oracle as a trivial forgery and forces \(\mathcal{B}\) to output 0 in that case.  Consequently, a successful run of \(\mathcal{B}\) implies that \(\mathcal{A}\) produced a pair \((M^*,\tau^*)\) that:
* was *valid* (passes verification), and
* was *new* with respect to the whole query list (including possibly a fresh tag for a previously‑queried message).
Hence the bound holds for strong unforgeability, not just ordinary unforgeability.

---

## 4. Conclusion

If \(F\) is a \(\epsilon\)-secure PRF (i.e. every polynomial‑time distinguisher has advantage at most \(\epsilon\)), then any MAC adversary making at most \(q\) tag queries has strong‑forge advantage at most
\[
    \epsilon + \frac{q+1}{|\mathcal{T}|}.
\]
Thus the MAC obtained by tagging with a PRF is **strongly unforgeable** with a concrete security reduction as required.
