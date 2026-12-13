# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be a pseudorandom function (PRF).  Define a MAC scheme \(\mathsf{MAC}= (\mathsf{KeyGen},\mathsf{Tag},\mathsf{Verify})\) by

- \(\mathsf{KeyGen}(1^k)\) chooses a key \(K \xleftarrow{\$}\{0,1\}^k\).
- \(\mathsf{Tag}_K(M) = F(K,M)\) for any message \(M\in\mathcal{X}\).
- \(\mathsf{Verify}_K(M,T)\) outputs *accept* iff \(T = F(K,M)\).

Then the MAC is **strongly unforgeable** (SUF‑CMA) in the model where the adversary has only a tagging oracle.  Moreover, for any MAC‑adversary \(A\) that makes at most \(q\) tag queries, we can construct a PRF‑adversary \(B\) such that

\[\operatorname{Adv}^{\text{SUF‑CMA}}_{\mathsf{MAC}}(A) \leq \operatorname{Adv}^{\text{PRF}}_{F}(B) + \frac{1}{|\mathcal{T}|} \tag{1}\]

where \(\operatorname{Adv}^{\text{PRF}}_{F}(B)\) is the distinguishing advantage of \(B\) against the PRF \(F\), and \(\frac{1}{|\mathcal{T}|}\) is the trivial probability of guessing a fresh tag.

---

## Proof Sketch

### 1. Games
We use a standard sequence‑of‑games argument.

* **Game 0 (Real MAC game).**
  - The challenger generates \(K\xleftarrow{\$}\{0,1\}^k\).
  - The adversary \(A\) receives a tagging oracle \(\mathcal{O}_\text{Tag}(M)=F(K,M)\) and can ask at most \(q\) queries.
  - After the query phase, \(A\) outputs a pair \((M^*,T^*)\).
  - \(A\) wins iff \(T^* = F(K,M^*)\) **and** \((M^*,T^*)\) was not returned by the tagging oracle (strong unforgeability).
  The success probability in Game 0 is precisely \(\operatorname{Adv}^{\text{SUF‑CMA}}_{\mathsf{MAC}}(A)\).

* **Game 1 (Replace PRF by a truly random function).**
  - Instead of using the keyed PRF, the challenger samples a random function \(R:\mathcal{X}\to\mathcal{T}\) (chosen uniformly from the set of all functions).
  - The tagging oracle now returns \(R(M)\).
  - All other steps are unchanged.
  The difference between Game 0 and Game 1 is exactly the PRF distinguishing advantage of a suitable adversary \(B\) that we now define.

### 2. Reduction from MAC forger to PRF distinguisher

Construct \(B\) as follows.

```
B receives oracle O(.).
It runs A, answering each Tag query M with O(M).
When A finishes, B outputs 1 (i.e., “this is a PRF”) iff A's forged pair (M*,T*) satisfies T* = O(M*) and (M*,T*) was never returned before.
Otherwise B outputs 0.
```
If the oracle given to \(B\) is the real PRF \(F(K,·)\), then the view of \(A\) is exactly Game 0, so the probability that \(B\) outputs 1 equals \(\Pr[\text{Game 0 win}] = \operatorname{Adv}^{\text{SUF‑CMA}}_{\mathsf{MAC}}(A)\).
If the oracle is a random function, \(B\) simulates Game 1, so its output‑1 probability equals \(\Pr[\text{Game 1 win}]\).
Therefore

\[\bigl|\Pr[\text{Game 0 win}] - \Pr[\text{Game 1 win}]\bigr|
    = \operatorname{Adv}^{\text{PRF}}_{F}(B).
\]

### 3. Bounding the success probability in Game 1

In Game 1 the adversary interacts with a truly random function \(R\).  The values \(R(M)\) for distinct queried messages are independent and uniformly distributed over \(\mathcal{T}\).

*If \(A\) outputs a fresh message* \(M^*\) (i.e., it never asked the tagging oracle for \(M^*\)), then the only way to succeed is to guess the correct tag value \(R(M^*)\).  Since \(R(M^*)\) is uniform on \(\mathcal{T}\) and independent of everything else, the probability of a correct guess is exactly \(1/|\mathcal{T}|\).

*If \(A\) re‑uses a previously queried message* \(M^*\) then the pair \((M^*,R(M^*))\) has already been given to \(A\); the strong unforgeability condition requires the forged pair to be **new**, so this case cannot lead to a win.

Consequently, regardless of the adversary’s strategy,

\[\Pr[\text{Game 1 win}] \le \frac{1}{|\mathcal{T}|}.\]

### 4. Putting the pieces together
Combining the reduction (step 2) with the bound for Game 1 (step 3) we obtain

\[\operatorname{Adv}^{\text{SUF‑CMA}}_{\mathsf{MAC}}(A)
   = \Pr[\text{Game 0 win}]
   \le \Pr[\text{Game 1 win}] + \operatorname{Adv}^{\text{PRF}}_{F}(B)
   \le \frac{1}{|\mathcal{T}|} + \operatorname{Adv}^{\text{PRF}}_{F}(B).
\]

Thus the MAC scheme is strongly unforgeable with concrete security bound (1).  The reduction loss is only the PRF advantage of \(B\); there is no additional factor depending on the number of queries \(q\) because the PRF‑reduction simulates the tagging oracle perfectly.

---

## Remarks
* The bound is tight: an optimal forger can succeed by simply guessing a fresh tag, achieving the \(1/|\mathcal{T}|\) term.
* If the tag space \(\mathcal{T}\) is exponentially large (e.g., \(\mathcal{T}=\{0,1\}^{n}\) with \(n\) large), the guessing term is negligible, and the security reduces essentially to the PRF security.
* The proof works in the *tag‑only* model (no verification oracle).  If a verification oracle were available, the same reduction would still go through, but the adversary could query the oracle on previously unseen messages; the analysis would then include an extra union bound over the verification queries, yielding a term \(q_{v}/|\mathcal{T}|\) where \(q_{v}\) is the number of verification queries.

---

**Conclusion.**  The MAC obtained by using a PRF directly as the tagging function is strongly unforgeable.  Any MAC forger’s advantage is bounded by the PRF distinguishing advantage of a derived adversary plus the negligible probability of guessing a fresh tag, as expressed in equation (1).
