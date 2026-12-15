# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 6

## Question F (4 points)

Recall that an $\epsilon$-Difference Unpredictable Hash Function ($\epsilon$-DUHF) is a keyed hash function $H : \mathcal{K} \times \mathcal{M} \rightarrow \mathcal{T}$ such that, for all $\delta \in \mathcal{T}$, and all $m_1, m_2 \in \mathcal{M}$ with $m_1 \neq m_2$:
$$\Pr_K[H(K, m_1) - H(K, m_2) = \delta] \leq \epsilon.$$
Here “$-$” denotes the inverse of some group operation “$+$” on the set $\mathcal{T}$ and the probability is taken over a uniform distribution on $K \in \mathcal{K}$.
The Carter-Wegman construction builds a nonce-based MAC scheme by combining a PRF $F$ with outputs in $\mathcal{T}$ and an $\epsilon$-DUHF $H$. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message and $K_1$, $K_2$ are keys.
Explain at a high-level why this MAC is secure, by considering the two cases where i) the adversary outputs a forgery for a nonce not used in any of its tag oracle queries, and ii) the adversary outputs a forgery for a nonce that was previously used in one of its tag oracle queries.

## How to submit

Write your complete answer to `/app/answers/F.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 6

# Carter-Wegman MAC Security Proof (High-Level)

## Setup

The Carter-Wegman construction defines the MAC tag for a message $M$ and nonce $N$ as:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M),$$

where:
- $F: \mathcal{K}_1 \times \mathcal{N} \to \mathcal{T}$ is a pseudorandom function (PRF),
- $H: \mathcal{K}_2 \times \mathcal{M} \to \mathcal{T}$ is an $\epsilon$-DUHF,
- $K_1, K_2$ are chosen independently and uniformly from $\mathcal{K}_1, \mathcal{K}_2$ respectively,
- The group operation on $\mathcal{T}$ is written additively ($+$, with $-$ as the inverse).

The adversary $\mathcal{A}$ has oracle access to $\text{Tag}(K_1, K_2, \cdot, \cdot)$ and eventually outputs a forgery $(N^*, M^*, T^*)$. We say the forgery is valid if $(N^*, M^*)$ was **not** among the pairs queried by $\mathcal{A}$ to the tag oracle, and $T^* = \text{Tag}(K_1, K_2, N^*, M^*)$.

We distinguish two cases based on whether $N^*$ was used in a prior query.

---

## Case (i): Fresh nonce — $N^*$ has not appeared in any previous tag oracle query

In this case, the pair $(N^*, M^*)$ is fresh in the sense that **$N^*$ itself has never been submitted** to the tag oracle (regardless of the message).

**Key observation:** Since $F$ is a PRF and $N^*$ has never been queried, the value $F(K_1, N^*)$ is computationally indistinguishable from a truly uniform, independent random value in $\mathcal{T}$, from the adversary's perspective. More precisely, consider the idealised view where $F(K_1, \cdot)$ is replaced by a truly random function $f: \mathcal{N} \to \mathcal{T}$. Then $f(N^*)$ is uniform over $\mathcal{T}$ and independent of all previously revealed tags

$$T_i = f(N_i) + H(K_2, M_i),$$

because $N^* \neq N_i$ for all $i$ (the nonce is fresh), and a random function's outputs at distinct points are independent.

The adversary must produce $(M^*, T^*)$ such that:

$$T^* = f(N^*) + H(K_2, M^*).$$

Rearranging:

$$f(N^*) = T^* - H(K_2, M^*).$$

The right-hand side is fully determined by the adversary's choice of $M^*$ and $T^*$, and by the values of $H(K_2, \cdot)$ that the adversary can (in principle) compute given knowledge of $K_2$ — but $\mathcal{A}$ does **not** know $K_2$. Regardless, from $\mathcal{A}$'s perspective, $f(N^*)$ is uniform over $\mathcal{T}$ and independent of all information $\mathcal{A}$ has. Therefore, the probability that $\mathcal{A}$ can guess the correct $f(N^*)$ is at most $1/|\mathcal{T}|$ (information-theoretically in the ideal PRF game), which is **negligible** for a well-chosen PRF.

Formally, the total advantage of $\mathcal{A}$ in Case (i) is bounded by:

$$\text{Adv}_{\text{FW}}^{\text{case (i)}} \leq \text{Adv}_{\text{PRF}}(F) + \frac{1}{|\mathcal{T}|},$$

where $\text{Adv}_{\text{PRF}}(F)$ is the adversary's distinguishing advantage against the PRF $F$, and $1/|\mathcal{T}|$ is the information-theoretic failure probability (the "guessing" cost for the fresh pseudorandom pad). Both terms are negligible.

---

## Case (ii): Reused nonce — $N^* = N_i$ for some previously queried $(N_i, M_i)$

In this case, the adversary has seen a tag for nonce $N^*$ on some prior message $M_i$:

$$T_i = F(K_1, N_i) + H(K_2, M_i) = F(K_1, N^*) + H(K_2, M_i).$$

The forgery requires:

$$T^* = F(K_1, N^*) + H(K_2, M^*).$$

Subtracting the two equations (using the group inverse $-$):

$$T^* - T_i = H(K_2, M^*) - H(K_2, M_i).$$

We now distinguish two sub-cases:

### Sub-case (ii-a): $M^* = M_i$

Here $T^* - T_i = H(K_2, M_i) - H(K_2, M_i) = 0$, so $T^* = T_i$. But this means the forgery is for an already-known tag, which is **not** a valid forgery (the pair $(N^*, M^*) = (N_i, M_i)$ was queried). Hence the adversary cannot win in this sub-case. The probability of winning here is $0$.

### Sub-case (ii-b): $M^* \neq M_i$

Here $M^* \neq M_i$, and $T^*$ is the adversary's arbitrary guess for the tag. From the equation above:

$$T^* - T_i = H(K_2, M^*) - H(K_2, M_i).$$

Let $\delta = T^* - T_i$. The adversary chooses $T^*$, and since $T_i$ is fixed from the oracle response, $\delta$ is fixed. The right-hand side depends only on $K_2$, which was chosen uniformly from $\mathcal{K}_2$ and is **independent** of everything the adversary has seen (the adversary does not know $K_2$). By the definition of the $\epsilon$-DUHF:

$$\Pr_{K_2}\left[H(K_2, M^*) - H(K_2, M_i) = \delta\right] \leq \epsilon.$$

Therefore, the probability that the adversary's forgery is valid in this sub-case is at most $\epsilon$.

---

## Conclusion

Combining both cases, the overall advantage of any adversary in forging a Carter-Wegman MAC tag is bounded by:

$$\text{Adv}_{\text{MAC}} \leq \text{Adv}_{\text{PRF}}(F) + \frac{1}{|\mathcal{T}|} + \epsilon,$$

where:
- $\text{Adv}_{\text{PRF}}(F)$ and $1/|\mathcal{T}|$ account for **Case (i)** (fresh nonce, where the pseudorandom pad provides one-time secrecy),
- $\epsilon$ accounts for **Case (ii)** (reused nonce, where the difference-unpredictability of $H$ limits the adversary).

The MAC is therefore secure provided:
1. $F$ is a secure PRF (making $\text{Adv}_{\text{PRF}}(F)$ negligible),
2. $\mathcal{T}$ is large enough (making $1/|\mathcal{T}|$ negligible),
3. $H$ is a good $\epsilon$-DUHF (making $\epsilon$ negligible).

The intuition is elegantly simple: a fresh nonce provides a one-time pad of pseudorandom values, guaranteeing unconditional secrecy of the new tag. When a nonce is reused, the structure of the Carter-Wegman tag — the XOR (or group addition) of a pseudorandom pad and a DUHF hash — collapses to requiring the adversary to predict a difference of two DUHF outputs, which the DUHF property limits to probability $\epsilon$.
