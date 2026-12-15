# Problem 1F: Security of the Carter-Wegman MAC

## The Carter-Wegman Construction

The Carter-Wegman MAC is defined as follows:

- **Key generation**: Choose $K_1 \xleftarrow{\$} \mathcal{K}_F$ for the PRF $F$ and $K_2 \xleftarrow{\$} \mathcal{K}_H$ for the DUHF $H$.
- **Tag$(K_1, K_2, N, M)$**: Compute $t = F(K_1, N) + H(K_2, M)$, where $+$ is the group operation on $\mathcal{T}$.
- **Verify$(K_1, K_2, N, M, t)$**: Output $1$ iff $t = F(K_1, N) + H(K_2, M)$.

Here, $F: \mathcal{K}_F \times \mathcal{N} \to \mathcal{T}$ is a secure PRF, and $H: \mathcal{K}_H \times \mathcal{M} \to \mathcal{T}$ is an $\epsilon$-DUHF. We assume $\mathcal{T}$ is an abelian group under $+$ with identity $0$.

---

## Security Intuition

A nonce-based MAC adversary $A$ proceeds by querying a Tag oracle with nonce-message pairs $(n_i, M_i)$ and receiving $t_i = F(K_1, n_i) + H(K_2, M_i)$, then outputting a forgery $(n^*, M^*, t^*)$. We analyze the two cases for the forgery nonce $n^*$.

---

### Case i): Forgery on a **fresh** nonce ($n^*$ was never queried)

Suppose $A$ queries nonces $n_1, \dots, n_q$, all distinct, and then outputs a forgery $(n^*, M^*, t^*)$ where $n^* \notin \{n_1, \dots, n_q\}$.

The tag for the forgery must satisfy:
$$t^* = F(K_1, n^*) + H(K_2, M^*).$$

**Key observation**: The value $F(K_1, n^*)$ depends on the PRF evaluated at a *fresh* input $n^*$. This value has **never appeared in any of the adversary's queries** and is independent of all observed tags $t_1, \dots, t_q$ (since each $t_i = F(K_1, n_i) + H(K_2, M_i)$ and $n^*$ is distinct from all $n_i$).

By the PRF security of $F$, the value $F(K_1, n^*)$ is computationally indistinguishable from a truly uniform random value $R(n^*) \xleftarrow{\$} \mathcal{T}$. Under this idealization, $F(K_1, n^*)$ is uniformly distributed and independent of everything $A$ has seen.

Therefore, the required tag $t^* = R(n^*) + H(K_2, M^*)$ is uniformly distributed over $\mathcal{T}$ from $A$'s perspective, regardless of which $t^*$ $A$ chooses. The probability that $A$ guesses the correct value is at most:

$$\frac{1}{|\mathcal{T}|}.$$

So in Case i), the adversary's advantage is bounded by the PRF advantage (for the indistinguishability step) plus $1/|\mathcal{T}|$ (the guessing probability).

---

### Case ii): Forgery on a **previously used** nonce ($n^* = n_j$ for some $j \in \{1, \dots, q\}$)

Suppose $A$ queries nonce $n_j$ with message $M_j$ and receives tag $t_j = F(K_1, n_j) + H(K_2, M_j)$, then attempts to forge for the same nonce $n^* = n_j$ but with a different message $M^* \neq M_j$.

The forgery must satisfy:
$$t^* = F(K_1, n_j) + H(K_2, M^*).$$

From the query, $A$ knows:
$$t_j = F(K_1, n_j) + H(K_2, M_j), \quad\text{so}\quad F(K_1, n_j) = t_j - H(K_2, M_j).$$

Substituting into the forgery equation:
$$t^* = t_j - H(K_2, M_j) + H(K_2, M^*),$$
which rearranges to:
$$t^* - t_j = H(K_2, M^*) - H(K_2, M_j).$$

Let $\delta = t^* - t_j$. The adversary chooses $t^*$ (and hence $\delta$), but does **not** know $H(K_2, M^*)$ or $H(K_2, M_j)$ individually — only the sum $F(K_1, n_j) + H(K_2, M_j)$ is revealed, and $F(K_1, n_j)$ masks $H(K_2, M_j)$.

**Key observation**: For any specific value $\delta \neq 0$ that $A$ chooses for $t^* - t_j$, the probability (over the random choice of $K_2$) that $H(K_2, M^*) - H(K_2, M_j) = \delta$ is bounded by the $\epsilon$-DUHF property:

$$\Pr_{K_2}\left[H(K_2, M^*) - H(K_2, M_j) = \delta\right] \leq \epsilon.$$

This holds because the DUHF definition guarantees that for **any** distinct $M^*, M_j$ and **any** $\delta \in \mathcal{T}$, this probability is at most $\epsilon$.

Since the adversary outputs exactly one forgery, the probability that their chosen $t^*$ satisfies the verification equation is at most $\epsilon$.

Note: if $t^* = t_j$ and $M^* \neq M_j$, then $\delta = 0$ and the verification would require $H(K_2, M^*) = H(K_2, M_j)$, which is a collision in $H$ — but the DUHF already bounds $\Pr[H(K_2, M^*) - H(K_2, M_j) = 0] \leq \epsilon$, so the bound holds in all cases.

---

## Summary

The Carter-Wegman MAC is secure because:

| Case | Condition | Success Probability |
|------|-----------|---------------------|
| (i) Fresh nonce | $n^*$ never queried | $\leq \dfrac{1}{|\mathcal{T}|}$ (PRF pseudorandomness) |
| (ii) Repeated nonce | $n^* = n_j$ for some queried $j$ | $\leq \epsilon$ (DUHF property) |

The overall security bound is:

$$\text{Adv}_{\text{Carter-Wegman}}[A] \leq \text{PRF-adv}[B, F] + \epsilon + \frac{1}{|\mathcal{T}|},$$

where the first term accounts for replacing $F$ with a random function, the second term accounts for forgeries on reused nonces (the DUHF property), and the third term accounts for guessing a tag under a fresh random nonce. Since all three terms are negligible when $F$ is a secure PRF, $H$ is an $\epsilon$-DUHF with small $\epsilon$, and $|\mathcal{T}|$ is large, the Carter-Wegman MAC is secure.
