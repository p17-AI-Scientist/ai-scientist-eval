# Problem 2D: Sketch Proof of Generic Security of Encrypt-then-MAC (EtM)

## 1. The EtM Construction and Security Assumptions

### 1.1 Construction

Let $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}_E, \mathsf{Dec}_E)$ be a symmetric encryption scheme and $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}_M, \mathsf{Vfy}_M)$ be a MAC scheme.

The **Encrypt-then-MAC** (EtM) composition $\Pi_{EtM} = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ is defined as follows:

- $\mathsf{KGen}()$: Pick $(k_E, k_M) \gets \mathsf{KGen}_E() \times \mathsf{KGen}_M()$.
- $\mathsf{Enc}_{(k_E, k_M)}(n, m)$:
  1. $c \gets \mathsf{Enc}_E(n, m)$.
  2. $\tau \gets \mathsf{Tag}_M(c)$.
  3. Output $(c, \tau)$.
- $\mathsf{Dec}_{(k_E, k_M)}(n, c, \tau)$:
  1. If $\mathsf{Vfy}_M(c, \tau) \neq \top$, output $\perp$.
  2. Otherwise, output $\mathsf{Dec}_E(n, c)$.

### 1.2 Security Assumptions

We make the following assumptions:

- **Assumption 1 (IND-CPA of $\Pi_E$).** The encryption scheme $\Pi_E$ is IND-CPA secure. That is, for every PPT adversary $\mathcal{A}_E$, $\mathsf{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_E)$ is negligible in the security parameter $\lambda$.

- **Assumption 2 (SUF-CMA of $\Pi_M$).** The MAC scheme $\Pi_M$ is strongly unforgeable under chosen-message attacks. That is, for every PPT adversary $\mathcal{A}_M$ with access to the tagging oracle $\mathsf{Tag}_M(\cdot)$, the advantage $\mathsf{Adv}^{\text{SUF-CMA}}_{\Pi_M}(\mathcal{A}_M)$ is negligible in $\lambda$.

A function $\varepsilon(\lambda)$ is *negligible* if for every positive polynomial $p(\cdot)$, there exists $N$ such that for all $\lambda > N$, $\varepsilon(\lambda) < 1/p(\lambda)$. The sum and product of negligible functions are negligible.

---

## 2. Proof Overview

We must show that $\Pi_{EtM}$ satisfies both IND-CPA security and INT-CTXT security. We prove each separately using a hybrid game-hopping argument.

---

## 3. Proof of IND-CPA Security

### 3.1 Game Sequence

Let $\mathcal{A}$ be an arbitrary PPT adversary making at most $q$ LR-queries, each with distinct nonces. We define four games:

**Game 0 (Real, $b = 0$):** The real IND-CPA game for $\Pi_{EtM}$ with challenge bit $b = 0$.
- Key: $(k_E, k_M) \gets \mathsf{KGen}()$.
- For each query $(n_i, m_{i,0}, m_{i,1})$, the oracle returns $(c_i, \tau_i) = (\mathsf{Enc}_E(n_i, m_{i,0}), \mathsf{Tag}_M(c_i))$.
- The challenge: $(c^*, \tau^*) = (\mathsf{Enc}_E(n^*, m_0), \mathsf{Tag}_M(c^*))$.

**Game 1 (Random Tags, $b = 0$):** Identical to Game 0, but all tags are replaced by independent uniformly random strings of the same length: $\tau_i \gets_R \{0, 1\}^{\ell_\tau}$ and $\tau^* \gets_R \{0, 1\}^{\ell_\tau}$.

**Game 2 (Random Tags, $b = 1$):** Identical to Game 1, but the challenge bit is $b = 1$. Query ciphertexts are $c_i = \mathsf{Enc}_E(n_i, m_{i,1})$, and tags are still random.

**Game 3 (Real, $b = 1$):** The real IND-CPA game for $\Pi_{EtM}$ with challenge bit $b = 1$.
- Query ciphertexts are $c_i = \mathsf{Enc}_E(n_i, m_{i,1})$ with real tags $\tau_i = \mathsf{Tag}_M(c_i)$.
- The challenge: $(c^*, \tau^*) = (\mathsf{Enc}_E(n^*, m_1), \mathsf{Tag}_M(c^*))$.

The IND-CPA advantage of $\mathcal{A}$ against $\Pi_{EtM}$ is bounded by the triangle inequality:

$$
\mathsf{Adv}^{\text{ind-cpa}}_{\Pi_{EtM}}(\mathcal{A})
\;\le\;
\underbrace{\left|\Pr[\text{Game 0: } b' = 1] - \Pr[\text{Game 1: } b' = 1]\right|}_{\mathbf{T}_{0\to 1}}
\;+\;
\underbrace{\left|\Pr[\text{Game 1: } b' = 1] - \Pr[\text{Game 2: } b' = 1]\right|}_{\mathbf{T}_{1\to 2}}
\;+\;
\underbrace{\left|\Pr[\text{Game 2: } b' = 1] - \Pr[\text{Game 3: } b' = 1]\right|}_{\mathbf{T}_{2\to 3}}
$$

### 3.2 Analysis of Transitions

**Transition $\mathbf{T}_{0\to 1}$ (Real tags $\to$ random tags, $b = 0$):**

We reduce to the pseudorandom function (PRF) security of $\Pi_M$. Construct a PRF adversary $\mathcal{B}_1$ that interacts with a PRF oracle $\mathcal{O}(\cdot)$:

1. For each LR-query $(n_i, m_{i,0}, m_{i,1})$, compute $c_i = \mathsf{Enc}_E(n_i, m_{i,0})$ and query $\tau_i \gets \mathcal{O}(c_i)$. Return $(c_i, \tau_i)$ to $\mathcal{A}$.
2. For the challenge, compute $c^* = \mathsf{Enc}_E(n^*, m_0)$, query $\tau^* \gets \mathcal{O}(c^*)$, and return $(c^*, \tau^*)$ to $\mathcal{A}$.

If $\mathcal{O} = \mathsf{Tag}_M$, the simulation is exactly Game 0. If $\mathcal{O}$ is a random function, then $\tau_i$ are independent uniform values on distinct inputs $c_i$ (distinct with overwhelming probability due to non-repeating nonces), making the simulation identically distributed to Game 1. Thus:

$$
\mathbf{T}_{0\to 1}
\;\le\; \mathsf{Adv}^{\text{prf}}_{\Pi_M}(\mathcal{B}_1)
\;\le\; \mathsf{negl}(\lambda).
$$

**Transition $\mathbf{T}_{1\to 2}$ (Random tags, $b = 0$ vs. $b = 1$):**

In both Game 1 and Game 2, all tags are uniformly random and independent of the underlying messages. The only difference is whether the challenge bit is $0$ or $1$. Since the tags are independent noise, $\mathcal{A}$'s advantage in distinguishing these two games reduces entirely to its ability to distinguish the encryptions of $m_0$ and $m_1$ under $\Pi_E$.

Formally, construct an IND-CPA adversary $\mathcal{A}'$ against $\Pi_E$: $\mathcal{A}'$ receives the $\Pi_E$ challenge bit $b$ and simulates the EtM game for $\mathcal{A}$:
- For each query $(n_i, m_{i,0}, m_{i,1})$, query the $\Pi_E$ oracle with $m_{i,b}$ to get $c_i$, pick $\tau_i \gets_R \{0, 1\}^{\ell_\tau}$, and return $(c_i, \tau_i)$.
- For the challenge, query the $\Pi_E$ oracle with $(m_0, m_1)$ to get $c^*$, pick $\tau^* \gets_R \{0, 1\}^{\ell_\tau}$, and return $(c^*, \tau^*)$.

If $b = 0$, $\mathcal{A}$'s view is exactly Game 1. If $b = 1$, $\mathcal{A}$'s view is exactly Game 2. Hence:

$$
\mathbf{T}_{1\to 2}
\;=\;
\left| \Pr[\mathcal{A}' \text{ wins in Game 1}] - \Pr[\mathcal{A}' \text{ wins in Game 2}] \right|
\;\le\; \mathsf{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}')
\;\le\; \mathsf{negl}(\lambda).
$$

**Transition $\mathbf{T}_{2\to 3}$ (Random tags $\to$ real tags, $b = 1$):**

This is symmetric to $\mathbf{T}_{0\to 1}$. Construct a PRF adversary $\mathcal{B}_3$ that simulates the EtM game with $b = 1$:
- For each query $(n_i, m_{i,0}, m_{i,1})$, compute $c_i = \mathsf{Enc}_E(n_i, m_{i,1})$, query $\tau_i \gets \mathcal{O}(c_i)$, return $(c_i, \tau_i)$.
- For the challenge, encrypt $m_1$, query $\tau^* \gets \mathcal{O}(c^*)$, return $(c^*, \tau^*)$.

If $\mathcal{O} = \mathsf{Tag}_M$, the simulation is exactly Game 3. If $\mathcal{O}$ is a random function, the simulation is exactly Game 2. Thus:

$$
\mathbf{T}_{2\to 3}
\;\le\; \mathsf{Adv}^{\text{prf}}_{\Pi_M}(\mathcal{B}_3)
\;\le\; \mathsf{negl}(\lambda).
$$

### 3.3 Conclusion for IND-CPA

Combining the three bounds:

$$
\mathsf{Adv}^{\text{ind-cpa}}_{\Pi_{EtM}}(\mathcal{A})
\;\le\;
\mathsf{Adv}^{\text{prf}}_{\Pi_M}(\mathcal{B}_1)
\;+\;
\mathsf{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}')
\;+\;
\mathsf{Adv}^{\text{prf}}_{\Pi_M}(\mathcal{B}_3)
\;\le\; \mathsf{negl}(\lambda).
$$

Since each term on the right-hand side is negligible, the total advantage is negligible. Thus, $\Pi_{EtM}$ is IND-CPA secure.

---

## 4. Proof of INT-CTXT Security

### 4.1 Definition of the Forgery Game

Let $\mathcal{A}$ be an adversary for the INT-CTXT game against $\Pi_{EtM}$. $\mathcal{A}$ has access to:

- **Encryption oracle $\mathcal{O}_{\text{enc}}(n, m)$:** Returns $(c, \tau) = (\mathsf{Enc}_E(n, m), \mathsf{Tag}_M(c))$ and records $c$ as a known ciphertext for nonce $n$.
- **Decryption oracle $\mathcal{O}_{\text{dec}}(n, c, \tau')$:** If $\mathsf{Vfy}_M(c, \tau') = \top$, returns $\mathsf{Dec}_E(n, c)$; otherwise, returns $\perp$. $\mathcal{A}$ is not allowed to query $(n, c, \tau')$ where $c$ was returned by $\mathcal{O}_{\text{enc}}$ for nonce $n$.

$\mathcal{A}$ wins (produces a forgery) if it outputs $(n^*, c^*, \tau^*)$ such that:
1. $\mathsf{Vfy}_M(c^*, \tau^*) = \top$ (the tag is valid),
2. $c^*$ was not output by $\mathcal{O}_{\text{enc}}$ for nonce $n^*$ (the ciphertext is fresh),
3. $\mathsf{Dec}_E(n^*, c^*) \neq \perp$ (the ciphertext decrypts successfully).

### 4.2 Reduction to SUF-CMA of the MAC

We construct a SUF-CMA adversary $\mathcal{B}$ against $\Pi_M$:

$\mathcal{B}$ receives a MAC key $k_M$ and has access to the tagging oracle $\mathsf{Tag}_{k_M}(\cdot)$. $\mathcal{B}$ simulates the EtM INT-CTXT game for $\mathcal{A}$:

1. **Encryption oracle simulation:** When $\mathcal{A}$ queries $(n, m)$:
   - Compute $c = \mathsf{Enc}_E(n, m)$.
   - Query $\tau \gets \mathsf{Tag}_{k_M}(c)$ and record $c$ as known.
   - Return $(c, \tau)$ to $\mathcal{A}$.

2. **Decryption oracle simulation:** When $\mathcal{A}$ queries $(n, c, \tau')$:
   - Compute $r = \mathsf{Vfy}_{k_M}(c, \tau')$.
   - If $r = \top$, return $\mathsf{Dec}_E(n, c)$; else return $\perp$.

3. **Forgery:** When $\mathcal{A}$ outputs $(n^*, c^*, \tau^*)$:
   - Check if $\mathsf{Vfy}_{k_M}(c^*, \tau^*) = \top$ and $c^*$ was not recorded as known.
   - If both conditions hold, output $(c^*, \tau^*)$ as $\mathcal{B}$'s forgery against $\Pi_M$.

### 4.3 Correctness and Tightness of the Reduction

- **Perfect simulation:** $\mathcal{B}$ perfectly simulates both oracles. The encryption oracle returns the correct EtM ciphertext, and the decryption oracle verifies the tag before decrypting, exactly as specified.

- **Forgery $\implies$ MAC forgery:** If $\mathcal{A}$ succeeds, then $\mathsf{Vfy}_M(c^*, \tau^*) = \top$ and $c^*$ is fresh (never queried to the MAC tagging oracle). Thus $(c^*, \tau^*)$ is a valid strong MAC forgery: a valid tag on a message never previously tagged.

- **Tight reduction:** $\mathcal{B}$ runs $\mathcal{A}$ with overhead polynomial in the query counts. $\mathcal{B}$ succeeds whenever $\mathcal{A}$ succeeds (the only failure mode would be a collision in $\mathsf{Enc}_E$, which occurs with negligible probability under IND-CPA security). Therefore:

$$
\mathsf{Adv}^{\text{int-ctxt}}_{\Pi_{EtM}}(\mathcal{A})
\;\le\;
\mathsf{Adv}^{\text{SUF-CMA}}_{\Pi_M}(\mathcal{B})
\;\le\; \mathsf{negl}(\lambda).
$$

Thus, $\Pi_{EtM}$ is INT-CTXT secure.

---

## 5. Summary of Results

| Security Notion | Bound | Depends On |
|---|---|---|
| IND-CPA of EtM | $\leq 2 \cdot \mathsf{Adv}^{\text{prf}}_{\Pi_M} + \mathsf{Adv}^{\text{ind-cpa}}_{\Pi_E}$ | MAC is a PRF; $\Pi_E$ is IND-CPA |
| INT-CTXT of EtM | $\leq \mathsf{Adv}^{\text{SUF-CMA}}_{\Pi_M}$ | $\Pi_M$ is SUF-CMA |

Since $\mathsf{Adv}^{\text{prf}}_{\Pi_M}$, $\mathsf{Adv}^{\text{ind-cpa}}_{\Pi_E}$, and $\mathsf{Adv}^{\text{SUF-CMA}}_{\Pi_M}$ are all negligible by our assumptions, both advantages for $\Pi_{EtM}$ are negligible.

---

## 6. Final Theorem

> **Theorem (Bellare–Namprempre, 2000).** If $\Pi_E$ is IND-CPA secure and $\Pi_M$ is SUF-CMA secure, then the EtM composition $\Pi_{EtM}$ is an AE-secure scheme satisfying both IND-CPA and INT-CTXT.

This proves that EtM is **generically secure**: the result holds uniformly for all IND-CPA encryption schemes and all SUF-CMA MAC schemes, regardless of their internal structure. The key insight is that authenticating the *ciphertext* (rather than the plaintext) ensures that the MAC tag reveals no information about the plaintext (for confidentiality) and that any forgery on the composed scheme translates directly into a MAC forgery (for integrity).

---

*End of Answer.*
