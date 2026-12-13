# Problem 1F — Security of the Carter-Wegman MAC

## Construction Recap

The Carter-Wegman MAC is defined as:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M),$$

where:
- $F$ is a PRF with outputs in the group $(\mathcal{T}, +)$,
- $H$ is an $\epsilon$-DUHF keyed by $K_2$,
- $N$ is a nonce and $M$ is the message,
- $K_1$ and $K_2$ are independent keys.

The verification algorithm recomputes $F(K_1, N) + H(K_2, M)$ and checks equality.

---

## Security Argument (Two-Case Analysis)

Let $\mathcal{A}$ be an adversary in the NU-CMA game. We bound its success probability by considering two mutually exclusive cases depending on whether the forgery nonce $N^*$ is fresh or reused.

We first consider the **ideal world**, where $F(K_1, \cdot)$ is replaced by a truly random function $f : \mathcal{N} \to \mathcal{T}$. The real-world advantage differs from the ideal by at most $\text{Adv}^{\text{PRF}}(\mathcal{B})$ for some PRF distinguisher $\mathcal{B}$, by a standard hybrid argument that replaces the PRF with a random function. We bound the adversary's winning probability in the ideal world case by case.

---

### Case (i): Fresh Nonce ($N^*$ was never queried)

The adversary outputs a forgery $(N^*, M^*, T^*)$ where $N^* \neq N_i$ for all queries $N_1, \dots, N_q$ submitted to the tag oracle.

In the ideal world, the random function value $f(N^*)$ is **uniformly distributed in $\mathcal{T}$** and is **independent** of all previous oracle responses (since each query used a different nonce, and $f$ is random). The required valid tag is:

$$T^* = f(N^*) + H(K_2, M^*).$$

From the adversary's perspective, $f(N^*)$ is a uniform random value in $\mathcal{T}$ that is completely independent of everything the adversary has seen (including $H(K_2, M^*)$, which is fixed once $K_2$ is chosen). Adding a uniform random group element to any fixed value $H(K_2, M^*)$ yields another uniform random value in $\mathcal{T}$. Therefore:

$$\Pr\big[T^* = f(N^*) + H(K_2, M^*)\big] = \frac{1}{|\mathcal{T}|},$$

which is negligible for a suitably large tag space. The adversary has no information to do better than random guessing.

**Conclusion for Case (i):** The probability of a successful forgery with a fresh nonce is at most $1/|\mathcal{T}|$, which is negligible.

---

### Case (ii): Reused Nonce ($N^* = N_j$ for some previously queried $N_j$)

Suppose the adversary queries $(N_j, M_j)$ and receives $T_j = F(K_1, N_j) + H(K_2, M_j)$. It then outputs a forgery $(N^*, M^*, T^*)$ where $N^* = N_j$ and $M^* \neq M_j$ (otherwise the pair would not be new, assuming the MAC is deterministic in $N$ and $M$).

The required valid tag is:

$$T^* = F(K_1, N_j) + H(K_2, M^*).$$

From the oracle response, the adversary knows $T_j = F(K_1, N_j) + H(K_2, M_j)$, so:

$$F(K_1, N_j) = T_j - H(K_2, M_j),$$

but the adversary does **not** know $K_2$, and therefore cannot compute $H(K_2, M_j)$. Rewriting the required tag in terms of known values:

$$T^* = T_j + \big(H(K_2, M^*) - H(K_2, M_j)\big).$$

The only unknown quantity is the **hash difference** $\Delta = H(K_2, M^*) - H(K_2, M_j)$, where $M^* \neq M_j$. By the $\epsilon$-DUHF property of $H$:

$$\Pr_{K_2}\big[H(K_2, M^*) - H(K_2, M_j) = \delta\big] \leq \epsilon \quad \text{for every } \delta \in \mathcal{T}.$$

Thus, no matter what strategy the adversary uses to predict $\Delta$ (even with unbounded computational power), its probability of guessing the correct value is at most $\epsilon$. Since the adversary knows $T_j$, guessing $\Delta$ correctly is equivalent to guessing the correct $T^*$. Hence:

$$\Pr\big[\text{forgery succeeds in Case (ii)}\big] \leq \epsilon.$$

**Conclusion for Case (ii):** The probability of a successful forgery with a reused nonce is at most $\epsilon$, which is small by the DUHF property of $H$.

---

## Overall Security Bound

Combining both cases and moving from the ideal world back to the real world:

$$\text{Adv}^{\text{NU-CMA}}(\mathcal{A}) \leq \text{Adv}^{\text{PRF}}(\mathcal{B}) + q \cdot \epsilon + \frac{1}{|\mathcal{T}|}.$$

Here $q$ is the total number of queries (the adversary may try multiple forgeries across different reused nonces, each with probability at most $\epsilon$), $\epsilon$ is the DUHF parameter, and $1/|\mathcal{T}|$ is the guessing probability for fresh nonces.

The Carter-Wegman MAC is therefore secure as long as:
- $F$ is a secure PRF (so $\text{Adv}^{\text{PRF}}$ is negligible),
- $H$ is an $\epsilon$-DUHF with $\epsilon$ negligible,
- the tag space $\mathcal{T}$ is large enough that $1/|\mathcal{T}|$ is negligible.

The construction elegantly separates the security concerns: the PRF handles nonce freshness (making fresh nonces hard to forge), while the DUHF handles the cost of nonce reuse (limiting forgery probability to $\epsilon$ even if the implementation is sloppy).
