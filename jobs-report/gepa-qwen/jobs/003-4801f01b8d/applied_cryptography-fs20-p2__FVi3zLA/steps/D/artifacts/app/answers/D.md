# Problem 2D: Sketch Proof of Generic Security of Encrypt-then-MAC (EtM)

## Security Assumptions

We assume the following about the component schemes:

1. **IND-CPA security of the encryption scheme** $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$: For every PPT adversary $\mathcal{A}_E$, the advantage $\text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}_E)$ is negligible in the security parameter $\lambda$.

2. **SUF-CMA security of the MAC scheme** $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$: For every PPT adversary $\mathcal{A}_M$, the advantage $\text{Adv}_{\Pi_M}^{\text{suf-cma}}(\mathcal{A}_M)$ is negligible in $\lambda$. We use SUF-CMA (strong unforgeability) rather than the weaker EUF-CMA, as EtM's ciphertext is the pair $(c, t)$ where both $c$ and $t$ are fixed for a given $c$ — so a forgery requires producing a *new* pair, which means either a new ciphertext or a new tag on an old ciphertext. SUF-CMA handles both.

The EtM composition $\Pi = \text{EtM}(\Pi_E, \Pi_M)$ is defined as:
- **Key Generation:** $(k_E, k_M) \xleftarrow{\$} \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$
- **Encryption:** $\text{Enc}((k_E, k_M), m) = (c, t) = (\text{Enc}_E(k_E, m), \text{Tag}(k_M, c))$
- **Decryption:** $\text{Dec}((k_E, k_M), (c, t)) = \begin{cases} \text{Dec}_E(k_E, c) & \text{if } \text{Vfy}(k_M, c, t) = 1 \\ \bot & \text{otherwise} \end{cases}$

We must show that $\Pi$ is AE-secure, i.e., it achieves both IND-CPA and INT-CTXT security.

---

## Part 1: IND-CPA Security of EtM

We prove IND-CPA security by a hybrid argument involving two games.

### Game 0 (Real Game)

The challenger chooses $b \xleftarrow{\$} \{0, 1\}$ and runs the standard IND-CPA experiment for $\Pi$:
- The challenger generates $(k_E, k_M)$.
- $\mathcal{A}$ queries $\text{Enc}(\cdot)$ on messages $m_1, m_2, \ldots$ and receives $(c_i, t_i) = (\text{Enc}_E(k_E, m_i), \text{Tag}(k_M, c_i))$.
- The challenger returns the challenge ciphertext $(c^*, t^*) = (\text{Enc}_E(k_E, m_b), \text{Tag}(k_M, c^*))$.
- $\mathcal{A}$ outputs $b'$.
- $\mathcal{A}$ wins if $b' = b$.

Let $\text{Win}_0$ be the event that $\mathcal{A}$ wins in Game 0. Then $\Pr[\text{Win}_0] = \frac{1}{2} + \text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$.

### Game 1 (MAC Tag Replaced by Random String)

Identical to Game 0, except the tag is replaced by a uniformly random string $r \in \{0, 1\}^\tau$ (where $\tau$ is the tag length):
- All encryption oracle answers are $(c_i, r_i)$ where each $r_i \xleftarrow{\$} \{0, 1\}^\tau$.
- The challenge ciphertext is $(c^*, r^*)$ where $r^* \xleftarrow{\$} \{0, 1\}^\tau$.

Let $\text{Win}_1$ be the event that $\mathcal{A}$ wins in Game 1.

### Bounding the Difference $|\Pr[\text{Win}_0] - \Pr[\text{Win}_1]|$

Suppose there exists an adversary $\mathcal{A}$ that can distinguish Game 0 from Game 1 with non-negligible advantage. We construct a MAC adversary $\mathcal{B}$ that breaks the SUF-CMA security of $\Pi_M$.

**Construction of $\mathcal{B}$:**

$\mathcal{B}$ receives the public key (if any) from its MAC challenger and simulates the IND-CPA game for $\mathcal{A}$:
1. $\mathcal{B}$ chooses $b \xleftarrow{\$} \{0, 1\}$ and generates $k_E \xleftarrow{\$} \text{KGen}_E(1^\lambda)$ on its own. It sends $m_0, m_1$ to its MAC challenger as the challenge messages for the IND-CPA game.
2. When $\mathcal{A}$ queries $\text{Enc}(m_i)$, $\mathcal{B}$ computes $c_i = \text{Enc}_E(k_E, m_i)$ and sends $c_i$ to its MAC challenger to obtain a tag (or random string) $t_i$.
3. $\mathcal{B}$ returns $(c_i, t_i)$ to $\mathcal{A}$.
4. For the challenge, $\mathcal{B}$ sends $m_0, m_1$ to its MAC challenger (which returns $c^* = \text{Enc}_E(k_E, m_b)$ and either $\text{Tag}(k_M, c^*)$ or a random string $r^*$). $\mathcal{B}$ returns $(c^*, t^*)$ to $\mathcal{A}$.
5. $\mathcal{A}$ outputs $b'$. $\mathcal{B}$ outputs the same bit $b'$.

If the MAC challenger returns real tags, $\mathcal{B}$'s simulation is identical to Game 0. If it returns random strings, $\mathcal{B}$'s simulation is identical to Game 1. Therefore:

$$\left| \Pr[\mathcal{B} \text{ wins (real)}] - \Pr[\mathcal{B} \text{ wins (random)}] \right| = \left| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] \right|$$

Since $\Pi_M$ is SUF-CMA secure, the left-hand side is negligible. Hence:

$$\left| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] \right| \leq \text{Adv}_{\Pi_M}^{\text{suf-cma}}(\mathcal{B}) = \text{negl}(\lambda)$$

### Analyzing Game 1

In Game 1, the tag $r^*$ is a uniformly random string completely independent of $c^*$ and $m_b$. The only information $\mathcal{A}$ has about $m_b$ comes from $c^* = \text{Enc}_E(k_E, m_b)$. Since $\Pi_E$ is IND-CPA secure, no PPT adversary can distinguish $\text{Enc}_E(k_E, m_0)$ from $\text{Enc}_E(k_E, m_1)$ with non-negligible advantage. The random tags in the queries and challenge provide no additional information (they are independent of all messages). Therefore:

$$\Pr[\text{Win}_1] = \frac{1}{2} + \text{negl}'(\lambda)$$

### Conclusion for IND-CPA

By triangle inequality:

$$\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[\text{Win}_0] - \frac{1}{2} \right| \leq \left| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] \right| + \left| \Pr[\text{Win}_1] - \frac{1}{2} \right| \leq \text{negl}(\lambda)$$

Thus, EtM is IND-CPA secure.

---

## Part 2: INT-CTXT Security of EtM

We prove INT-CTXT security by a direct reduction to the SUF-CMA security of $\Pi_M$.

### The INT-CTXT Game for EtM

The adversary $\mathcal{A}$ interacts with the challenger as follows:
1. $(k_E, k_M)$ is generated.
2. $\mathcal{A}$ queries $\text{Enc}(\cdot)$ on messages $m_1, \dots, m_{q_E}$, receiving $(c_i, t_i) = (\text{Enc}_E(k_E, m_i), \text{Tag}(k_M, c_i))$.
3. $\mathcal{A}$ may also query $\text{Dec}(\cdot)$ on ciphertexts of its choice (excluding the challenge ciphertext, if any).
4. $\mathcal{A}$ outputs a forgery $(c^*, t^*)$.
5. $\mathcal{A}$ wins if $\text{Dec}((k_E, k_M), (c^*, t^*)) \neq \bot$ and $(c^*, t^*) \notin \{(c_1, t_1), \ldots, (c_{q_E}, t_{q_E})\}$.

Note that $\text{Dec} \neq \bot$ means $\text{Vfy}(k_M, c^*, t^*) = 1$ and $\text{Dec}_E(k_E, c^*) \neq \bot$.

### Reduction to SUF-CMA

Suppose there exists a PPT adversary $\mathcal{A}$ that wins the INT-CTXT game for EtM with non-negligible probability. We construct a MAC adversary $\mathcal{B}$ that breaks the SUF-CMA security of $\Pi_M$.

**Construction of $\mathcal{B}$:**

1. $\mathcal{B}$ receives the MAC verification key (if any) from its MAC challenger.
2. $\mathcal{B}$ generates $k_E \xleftarrow{\$} \text{KGen}_E(1^\lambda)$ on its own.
3. When $\mathcal{A}$ queries $\text{Enc}(m_i)$, $\mathcal{B}$ computes $c_i = \text{Enc}_E(k_E, m_i)$ and sends $c_i$ to its MAC challenger, receiving $t_i$. $\mathcal{B}$ returns $(c_i, t_i)$ to $\mathcal{A}$.
4. When $\mathcal{A}$ queries $\text{Dec}((c, t))$, $\mathcal{B}$ forwards $t$ to its MAC challenger for verification of $(c, t)$. If $\text{Vfy} = 0$, $\mathcal{B}$ returns $\bot$. Otherwise, $\mathcal{B}$ computes $\text{Dec}_E(k_E, c)$ and returns the result.
5. $\mathcal{A}$ outputs a forgery $(c^*, t^*)$. $\mathcal{B}$ outputs $(c^*, t^*)$ as its MAC forgery.

### Correctness of the Reduction

We argue that if $\mathcal{A}$ wins (produces a valid forgery), then $\mathcal{B}$ produces a valid SUF-CMA forgery:

- $\mathcal{A}$ wins means $\text{Vfy}(k_M, c^*, t^*) = 1$ and $(c^*, t^*)$ was never returned by the encryption oracle.
- Since the MAC is deterministic, $(c^*, t^*)$ being a new pair means either $c^* \neq c_i$ for all $i$, or (even if $c^* = c_i$ for some $i$) we have $t^* \neq t_i$.
- However, since $\mathcal{B}$ queries the MAC challenger for every $c_i$ the encryption oracle returned, and the MAC challenger's responses are real tags, we have $c^* \neq c_i$ for all $i$ (otherwise $t^* = \text{Tag}(k_M, c^*) = t_i$, contradicting the forgery condition). Thus $(c^*, t^*)$ is a new pair $(c, t)$ where $c$ was never queried to the MAC oracle, or equivalently, it is a fresh $(c, t)$ pair.
- $\text{Vfy}(k_M, c^*, t^*) = 1$ confirms the forgery is valid.
- Therefore, $\mathcal{B}$ outputs a valid SUF-CMA forgery.

It follows that:

$$\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{suf-cma}}(\mathcal{B})$$

Since $\Pi_M$ is SUF-CMA secure, the right-hand side is negligible. Hence $\Pi$ is INT-CTXT secure.

---

## Final AE Security Bound

Combining both parts, for any PPT adversary $\mathcal{A}$ against AE security of the EtM composition:

$$\text{Adv}_{\text{EtM}(\Pi_E, \Pi_M)}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}_E) + \text{Adv}_{\Pi_M}^{\text{suf-cma}}(\mathcal{A}_M)$$

where $\mathcal{A}_E$ and $\mathcal{A}_M$ are PPT adversaries constructed from $\mathcal{A}$ with roughly the same running time and query complexity. Since both terms on the right are negligible by assumption, the left-hand side is negligible.

**Therefore, EtM is generically secure as an AE scheme.**

---

## Summary of the Proof

| Component | Assumption | Reduction |
|-----------|-----------|-----------|
| **IND-CPA** | $\Pi_E$ is IND-CPA secure | Hybrid argument: replace real MAC tags with random strings (indistinguishable by SUF-CMA of $\Pi_M$), then IND-CPA of $\Pi_E$ gives the result |
| **INT-CTXT** | $\Pi_M$ is SUF-CMA secure | Direct reduction: any valid forgery $(c^*, t^*)$ on a new ciphertext is also a valid MAC forgery |
| **AE (combined)** | Both above | Sum bound via hybrid argument |

---

### References

- M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1880, pp. 571–587, Springer, 2000.
- M. Bellare and P. Rogaway, "The security of triple encryption and a framework for code-based protocol analysis," *Lecture Notes in Computer Science*, vol. 3156, pp. 446–461, Springer, 2004.
