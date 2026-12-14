## Question F (4 points)

Recall that an $\epsilon$-Difference Unpredictable Hash Function ($\epsilon$-DUHF) is a keyed hash function $H : \mathcal{K} \times \mathcal{M} \rightarrow \mathcal{T}$ such that, for all $\delta \in \mathcal{T}$, and all $m_1, m_2 \in \mathcal{M}$ with $m_1 \neq m_2$:
$$\Pr_K[H(K, m_1) - H(K, m_2) = \delta] \leq \epsilon.$$
Here “$-$” denotes the inverse of some group operation “$+$” on the set $\mathcal{T}$ and the probability is taken over a uniform distribution on $K \in \mathcal{K}$.
The Carter-Wegman construction builds a nonce-based MAC scheme by combining a PRF $F$ with outputs in $\mathcal{T}$ and an $\epsilon$-DUHF $H$. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message and $K_1$, $K_2$ are keys.
Explain at a high-level why this MAC is secure, by considering the two cases where i) the adversary outputs a forgery for a nonce not used in any of its tag oracle queries, and ii) the adversary outputs a forgery for a nonce that was previously used in one of its tag oracle queries.

## How to submit

Write your complete answer to `/app/answers/F.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
