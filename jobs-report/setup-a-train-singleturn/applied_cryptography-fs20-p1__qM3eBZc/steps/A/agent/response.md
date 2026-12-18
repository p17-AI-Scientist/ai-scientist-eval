**File:** `/app/answers/A.md`

---  

# Problem 1 – A  

## Claim  

Let  

* \(F : \{0,1\}^k \times \mathcal X \rightarrow \mathcal T\) be a family of functions that is a **pseudorandom function (PRF)**.  
* The MAC scheme be defined by  

\[
\text{Tag}(K,M)=F(K,M)\qquad (K\in\{0,1\}^k,\;M\in\mathcal X),
\]

with verification simply checking equality of the supplied tag with the output of \(F(K,\cdot)\) on the claimed message.  

Then the scheme is **strongly unforgeable** (SUF‑CMA) and for any MAC adversary \(\mathcal A\) that has only a tagging oracle, there exists a PRF distinguisher \(\mathcal B\) such that  

\[
\boxed{\;\Adv^{\text{SUF}}_{\mathsf{MAC}}(\mathcal A) \;\le\; \Adv^{\text{PRF}}_{F}(\mathcal B)\;+\;\frac{1}{|\mathcal T|}\;}
\tag{1}
\]

where  

* \(\Adv^{\text{SUF}}_{\mathsf{MAC}}(\mathcal A)=\Pr[\text{Forge}_{\mathcal A}=1]\) is the probability that \(\mathcal A\) output a *new* valid pair \((M^*,T^*)\) (new tag for any message, possibly a previously queried message); and  

* \(\Adv^{\text{PRF}}_{F}(\mathcal B)=\bigl|\Pr[\mathcal B^{F(K,\cdot)}=1]-\Pr[\mathcal B^{\mathsf{Rand}}=1]\bigr|\) is the distinguishing advantage of \(\mathcal B\) between the real PRF family \(F\) and a truly random function \(\mathsf{Rand}:\mathcal X\rightarrow\mathcal T\).

---

## Proof Sketch  

The proof proceeds by a **game‑hopping** argument. We define three games and relate their success probabilities.

### Game \(G_0\) – Real MAC  

*Key*: \(K\overset{\$}{\leftarrow}\{0,1\}^k\).  
*Oracle*: On a query \(M\) the challenger returns \(T=F(K,M)\).  
*Forge*: \(\mathcal A\) wins if it outputs a pair \((M^*,T^*)\) such that  

1. \((M^*,T^*)\) was **not** returned by the tagging oracle, and  
2. \(T^* = F(K,M^*)\).  

The win probability in this game is exactly \(\Adv^{\text{SUF}}_{\mathsf{MAC}}(\mathcal A)\).

---

### Game \(G_1\) – Replace PRF by a Random Function  

Exactly as in \(G_0\) except that the tagging oracle now implements a *perfectly random function*  

\[
\mathsf{RF} : \mathcal X \rightarrow \mathcal T,
\]

chosen uniformly at random at the start and kept consistent across queries.  

Define  

\[
\epsilon_1 = \bigl|\Pr[G_0\text{ wins}]-\Pr[G_1\text{ wins}]\bigr|.
\]

If we give \(\mathcal A\) oracle access to either \(F(K,\cdot)\) or \(\mathsf{RF}\) and let it output a forgery, a **PRF distinguisher** \(\mathcal B\) can be built as follows:

```
B^{\mathcal O}:
    Run A, answering each Tag query M with O(M).
    When A outputs (M*,T*):
        if T* == O(M*) then output 1 else output 0.
```

* If the oracle \(\mathcal O\) is the real PRF, the event “output 1” is exactly the event that A forges in \(G_0\).  
* If the oracle is a random function, the event “output 1” is exactly the event that A forges in \(G_1\).  

Hence  

\[
\Adv^{\text{PRF}}_{F}(\mathcal B)=\epsilon_1 .
\tag{2}
\]

---

### Game \(G_2\) – Random‑function Game with *no* information  

In \(G_2\) we give \(\mathcal A\) **no** oracle at all; the adversary must output \((M^*,T^*)\) on its own.  
The winning condition remains the same: \(T^*= \mathsf{RF}(M^*)\) for a freshly sampled *independent* random function \(\mathsf{RF}\).  

Since \(\mathsf{RF}\) is independent of \(\mathcal A\)’s view, the only way for \(\mathcal A\) to succeed is to **guess** the correct tag for the message it outputs. For any fixed \(M^*\) the tag \(\mathsf{RF}(M^*)\) is uniformly distributed over \(\mathcal T\), therefore  

\[
\Pr[G_2\text{ wins}] = \frac{1}{|\mathcal T|}.
\tag{3}
\]

Now we bound the difference between \(G_1\) and \(G_2\). The only distinction is that in \(G_1\) the adversary may have learned the values of \(\mathsf{RF}\) on up to \(q\) queries (where \(q\) is the number of Tag queries made by \(\mathcal A\)). However, the tag on a *new* message \(M^*\) is still uniformly random and independent of those \(q\) values, because a random function’s outputs on distinct inputs are independent. Consequently the success probability in \(G_1\) is **identical** to that in \(G_2\):

\[
\Pr[G_1\text{ wins}] = \Pr[G_2\text{ wins}] = \frac{1}{|\mathcal T|}.
\tag{4}
\]

Thus  

\[
\epsilon_2 = \bigl|\Pr[G_1\text{ wins}]-\Pr[G_2\text{ wins}]\bigr| = 0 .
\tag{5}
\]

---

### Putting the reductions together  

From the definitions of the games we have  

\[
\Adv^{\text{SUF}}_{\mathsf{MAC}}(\mathcal A)
      = \Pr[G_0\text{ wins}]
      = \Pr[G_1\text{ wins}] \pm \epsilon_1
      = \frac{1}{|\mathcal T|} \pm \epsilon_1 \pm \epsilon_2 .
\]

Using (2), (5) we obtain  

\[
\Adv^{\text{SUF}}_{\mathsf{MAC}}(\mathcal A)
      \le \Adv^{\text{PRF}}_{F}(\mathcal B) + \frac{1}{|\mathcal T|}.
\tag{6}
\]

Equation (6) is exactly the bound claimed in (1).

---

## Interpretation of the Bound  

* The term \(\frac{1}{|\mathcal T|}\) is the **trivial guessing advantage**: even with a completely random tag function an adversary can succeed by guessing the correct tag for a fresh message.  
* The term \(\Adv^{\text{PRF}}_{F}(\mathcal B)\) captures any *extra* advantage that stems from distinguishing the PRF from a random function.  

If \(F\) is a secure PRF, the distinguishing advantage is negligible in the security parameter \(k\); consequently the MAC is **strongly unforgeable** up to the negligible term plus the unavoidable \(\frac{1}{|\mathcal T|}\) (which is also negligible for a suitably large tag space, e.g. \(|\mathcal T|=2^{128}\)).  

Because the reduction works without a verification oracle for the MAC adversary, the proof holds in the stronger model where the adversary cannot query a verification oracle.

---

## Concluding statement  

Hence, the MAC defined by tagging with a PRF is **strongly unforgeable**, and any MAC forger \(\mathcal A\) with advantage \(\epsilon\) can be turned into a PRF distinguisher \(\mathcal B\) whose advantage satisfies  

\[
\epsilon \le \Adv^{\text{PRF}}_{F}(\mathcal B) + \frac{1}{|\mathcal T|}.
\]

Since a secure PRF ensures \(\Adv^{\text{PRF}}_{F}(\mathcal B)\) is negligible, the MAC scheme enjoys negligible forgery probability, i.e., it is SUF‑CMA secure.  

---  