# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 1 (25 points)

## Problem context

This question is about PRFs and nonce-based MAC algorithms.

## Question A (6 points)

One can construct a MAC scheme from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ by defining the Tag algorithm as follows: for $K \in \{0, 1\}^k$ and $M \in \mathcal{X}$, define $\text{Tag}(K, M) = F(K, M)$. Give a sketch proof that the resulting scheme is strongly unforgeable, stating a concrete security bound on the advantage of a MAC adversary $A$ in terms of the PRF advantage of a related adversary $B$. (You may use a security model in which the MAC adversary does not have access to a verification oracle.)

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 1 – Question A

**MAC construction**

- PRF: \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\)
- Key generation: choose \(K \gets \{0,1\}^k\)
- Tag algorithm: \(\text{Tag}(K,M) = F(K,M)\)
- Verification: accept iff the supplied tag equals \(F(K,M)\).

---

## Sketch of strong unforgeability proof

We prove that any MAC adversary \(\mathcal A\) that makes at most \(q\) tag queries and outputs a forged pair \((M^*,T^*)\) with \(T^* = \text{Tag}(K,M^*)\) and \(M^*\) not equal to any queried message, can be turned into a PRF distinguisher \(\mathcal B\) with roughly the same advantage.

### Games

| Game | Description |
|------|-------------|
| **G0** (Real MAC) | The challenger samples a random key \(K\) and answers each tag query of \(\mathcal A\) with \(F(K,\cdot)\).  The forgery is accepted if \(T^* = F(K,M^*)\) and \(M^*\) was never queried. |
| **G1** (PRF‑random) | The challenger samples a truly random function \(R : \mathcal{X} \rightarrow \mathcal{T}\) and answers each tag query with \(R(\cdot)\).  The forgery is accepted if \(T^* = R(M^*)\) and \(M^*\) was never queried. |

The only difference between the games is the oracle used for tag generation.

### Relating the games to the PRF advantage

Define a PRF adversary \(\mathcal B\) that interacts with its own oracle \(\mathcal O\) (either \(F(K,\cdot)\) or a random function).  \(\mathcal B\) simulates the MAC game for \(\mathcal A\) as follows:

1. When \(\mathcal A\) issues a tag query on \(M\), \(\mathcal B\) returns \(\mathcal O(M)\).
2. After \(\mathcal A\) outputs a candidate forgery \((M^*,T^*)\), \(\mathcal B\) checks whether \(M^*
   \) was never queried and whether \(T^* = \mathcal O(M^*)\).  If both hold, \(\mathcal B\) outputs **1** (guess that its oracle is the PRF); otherwise it outputs **0**.

It is straightforward to see that:
- If \(\mathcal O = F(K,\cdot)\) (the PRF case), the view of \(\mathcal A\) is exactly that of Game G0, so \(\Pr[\mathcal B\text{ outputs }1 \,|\, \mathcal O=F] = \Pr[\mathcal A\text{ forges in G0}] = \text{Adv}^{\text{SUF-CMA}}_{\mathcal A}\).
- If \(\mathcal O\) is a truly random function, the view corresponds to Game G1.  Because \(R\) is random and independent of the messages, the probability that \(\mathcal A\) outputs a valid forgery is at most the probability of guessing the correct tag for a fresh message, i.e. \(1/|\mathcal{T}|\).  Hence
  \[\Pr[\mathcal B\text{ outputs }1 \,|\, \mathcal O=R] \le \frac{1}{|\mathcal{T}|}.\]

Therefore the distinguishing advantage of \(\mathcal B\) is
\[\text{Adv}^{\text{PRF}}_{\mathcal B} = \big|\Pr[\mathcal B=1 \,|\, F]\ -\ \Pr[\mathcal B=1 \,|\, R]\big|
   = \text{Adv}^{\text{SUF-CMA}}_{\mathcal A} - \frac{1}{|\mathcal{T}|}.
\]
Re‑arranging gives a concrete security bound for the MAC adversary:
\[
\text{Adv}^{\text{SUF-CMA}}_{\mathcal A}
   \le \text{Adv}^{\text{PRF}}_{\mathcal B} + \frac{1}{|\mathcal{T}|}.
\]
The extra term \(1/|\mathcal{T}|\) is negligible for any reasonable tag space (e.g., \(|\mathcal{T}| = 2^{n}\) with \(n \ge 128\)).

---

## Concrete security statement

Let \(\mathcal A\) be any (adaptive) MAC adversary that makes at most \(q\) queries to the Tag oracle and outputs a forgery with success probability \(\epsilon\).  Construct \(\mathcal B\) as above.  Then
\[
\epsilon \;\le\; \text{Adv}^{\text{PRF}}_{\mathcal B}(q) \;+\; \frac{1}{|\mathcal{T}|}.
\]
Thus, the MAC scheme is **strongly unforgeable** under the assumption that \(F\) is a secure PRF; the reduction loss is at most the size of the tag space.

---

*The proof follows the standard PRF‑to‑MAC reduction (see, e.g., Bellare‑Rogaway 1995).  No verification oracle is used, which matches the exam’s model.*
