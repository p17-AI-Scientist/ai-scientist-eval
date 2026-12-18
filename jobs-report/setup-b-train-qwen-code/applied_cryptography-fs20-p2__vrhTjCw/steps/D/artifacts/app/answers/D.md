# Problem 2, Question D — Sketch Proof that EtM is Generically Secure

## 1. Theorem Statement

**Theorem (Bellare–Namprempre, 2000).** Let $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ be a symmetric encryption scheme and $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ be a message authentication code scheme. Define $\Pi_{\text{EtM}} = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ as the Encrypt-then-MAC composition:

$$\begin{aligned}
\mathsf{KGen}(1^\lambda) &: \quad k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda),\;\; k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda),\;\; \text{output } k = (k_E, k_M) \\
\mathsf{Enc}_{(k_E, k_M)}(m) &: \quad c \leftarrow \mathsf{Enc}_{k_E}(m),\;\; \tau \leftarrow \mathsf{Tag}_{k_M}(c),\;\; \text{output } (c, \tau) \\
\mathsf{Dec}_{(k_E, k_M)}(c, \tau) &: \quad \text{if } \mathsf{Vfy}_{k_M}(c, \tau) = 0 \text{ output } \perp; \text{ else output } \mathsf{Dec}_{k_E}(c)
\end{aligned}$$

Then for any adversary $\mathcal{A}$ against the AE security of $\Pi_{\text{EtM}}$, there exist adversaries $\mathcal{A}_E$ and $\mathcal{A}_M$ such that:

$$\mathsf{Adv}^{\mathsf{ae}}_{\Pi_{\text{EtM}}}(\mathcal{A}) \;\leq\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_E}(\mathcal{A}_E) \;+\; \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M)$$

where the resources of $\mathcal{A}_E$ and $\mathcal{A}_M$ are at most those of $\mathcal{A}$ (plus negligible overhead).

**Security assumptions:**
1. $\Pi_E$ is **IND-CPA secure** — confidentiality of encryption.
2. $\Pi_M$ is **EUF-CMA secure** — existential unforgeability of the MAC under adaptive chosen-message attacks.

---

## 2. Proof Strategy

We prove the theorem using a **sequence-of-games** argument. We define a sequence of games and bound the difference between consecutive games. The key insight is that the two components of EtM are independent: encryption uses $k_E$ and MAC uses $k_M$, so we can analyze them separately.

We split the AE advantage into its two components:

$$\mathsf{Adv}^{\mathsf{ae}}_{\Pi_{\text{EtM}}}(\mathcal{A}) \;=\; \max\Bigl\{\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_{\text{EtM}}}(\mathcal{A}),\;\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi_{\text{EtM}}}(\mathcal{A})\Bigr\}$$

and bound each term separately.

---

## 3. Part I: EtM Achieves IND-CPA Security

### 3.1 Game Sequence

**Game 0 (Real EtM IND-CPA game):**

1. Challenger chooses $k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda)$, $k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda)$, and sets $k = (k_E, k_M)$.
2. Challenger chooses $b \xleftarrow{\$} \{0, 1\}$.
3. Adversary $\mathcal{A}$ has access to an EtM encryption oracle $\mathcal{O}_{\text{EtM}}(\cdot)$: on input $m$, it returns $(\mathsf{Enc}_{k_E}(m), \mathsf{Tag}_{k_M}(\mathsf{Enc}_{k_E}(m)))$.
4. $\mathcal{A}$ outputs two equal-length messages $m_0, m_1$.
5. Challenger computes $c^* \leftarrow \mathsf{Enc}_{k_E}(m_b)$, $\tau^* \leftarrow \mathsf{Tag}_{k_M}(c^*)$, and sends $(c^*, \tau^*)$ to $\mathcal{A}$.
6. $\mathcal{A}$ may continue querying the encryption oracle.
7. $\mathcal{A}$ outputs a guess $b'$.
8. $\mathcal{A}$ wins if $b' = b$.

**Game 1 (Random MAC tags):**

Same as Game 0, except:
- All MAC tags $\tau$ returned by the encryption oracle (including the challenge tag $\tau^*$) are replaced with uniformly random strings $\rho \xleftarrow{\$} \{0, 1\}^{|\tau|}$ of the same length.

Let $\mathsf{Win}_i$ be the event that $\mathcal{A}$ wins Game $i$. We bound $|\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]|$.

### 3.2 Bounding the Difference Between Game 0 and Game 1

We construct an adversary $\mathcal{A}_M$ against the EUF-CMA security of $\Pi_M$:

- $\mathcal{A}_M$ receives $k_M$ and access to a signing oracle $\mathsf{Tag}_{k_M}(\cdot)$.
- $\mathcal{A}_M$ generates $k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda)$.
- $\mathcal{A}_M$ simulates **Game 0** for $\mathcal{A}$, using its signing oracle to compute real MAC tags.
- When $\mathcal{A}$ outputs $b'$, $\mathcal{A}_M$ forwards it and halts.

If $\mathcal{A}$ can distinguish Game 0 from Game 1, then $\mathcal{A}_M$ can distinguish a real tag from a random tag. More directly: the difference $|\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]|$ is exactly the advantage of $\mathcal{A}_M$ in distinguishing real MAC outputs from random in a chosen-message setting.

However, a cleaner argument uses the **unforgeability** property. Note that in Game 1, all tags are random. If $\mathcal{A}$ wins Game 1, it means $\mathcal{A}$ can distinguish encryptions even when the tags provide zero information about the ciphertext (they are uniform and independent). More importantly, we can directly construct a forger:

**Claim:** $|\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]| \leq \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M')$ for some $\mathcal{A}_M'$.

**Proof of claim:** Consider a forger $\mathcal{A}_M'$ that simulates Game 1 (with random tags) for $\mathcal{A}$. If $\mathcal{A}$ outputs a forged ciphertext $(c^*, \tau^*)$ where $\mathsf{Vfy}_{k_M}(c^*, \tau^*) = 1$ and $c^*$ was not returned by the oracle, then $\mathcal{A}_M'$ outputs $(c^*, \tau^*)$ as its forgery. In Game 1, random tags verify with negligible probability, so $\mathcal{A}_M'$ succeeds with probability approximately equal to $\Pr[\mathsf{Win}_1]$. The difference $\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]$ is bounded by the probability of distinguishing real from random tags, which is itself bounded by the EUF-CMA advantage.

More precisely, by a standard hybrid argument over the $q$ oracle queries, replacing tags one-by-one with random values yields:

$$|\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]| \;\leq\; q \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M')$$

Since $q$ is polynomial, this difference is negligible if $\Pi_M$ is EUF-CMA secure.

### 3.3 Bounding the Advantage in Game 1

In Game 1, all MAC tags are uniformly random and independent of everything else. Thus, the tags provide **no information** about the plaintext $m_b$. The only link between $\mathcal{A}$ and $b$ is through the ciphertext $c^* = \mathsf{Enc}_{k_E}(m_b)$, which is IND-CPA secure.

We construct an adversary $\mathcal{A}_E$ against the IND-CPA security of $\Pi_E$:

- $\mathcal{A}_E$ receives $k_E$ and access to $\mathsf{Enc}_{k_E}(\cdot)$.
- $\mathcal{A}_E$ generates $k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda)$.
- On each encryption query $m$ from $\mathcal{A}$:
  - $\mathcal{A}_E$ queries $c \leftarrow \mathsf{Enc}_{k_E}(m)$ from its oracle.
  - $\mathcal{A}_E$ draws $\rho \xleftarrow{\$} \{0, 1\}^{|\tau|}$ and returns $(c, \rho)$ to $\mathcal{A}$.
- When $\mathcal{A}$ outputs $(m_0, m_1)$:
  - $\mathcal{A}_E$ forwards them to its oracle, receives $c^* \leftarrow \mathsf{Enc}_{k_E}(m_b)$.
  - $\mathcal{A}_E$ draws $\rho^* \xleftarrow{\$} \{0, 1\}^{|\tau|}$ and returns $(c^*, \rho^*)$ to $\mathcal{A}$.
- $\mathcal{A}$ outputs $b'$. $\mathcal{A}_E$ outputs $b'$.

Since all tags are random in Game 1, the view of $\mathcal{A}$ in Game 1 is identically distributed to the simulation above. Thus:

$$\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_{\text{EtM}}}(\mathcal{A}) \;\leq\; q \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M') \;+\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_E}(\mathcal{A}_E)$$

Since both terms on the right are negligible (by the EUF-CMA security of $\Pi_M$ and the IND-CPA security of $\Pi_E$), the IND-CPA advantage of $\mathcal{A}$ against $\Pi_{\text{EtM}}$ is negligible.

---

## 4. Part II: EtM Achieves INT-CTXT Security

We prove that EtM is INT-CTXT secure by direct reduction to the EUF-CMA security of $\Pi_M$.

Let $\mathcal{A}$ be an adversary against the INT-CTXT security of $\Pi_{\text{EtM}}$. We construct an adversary $\mathcal{A}_M$ against the EUF-CMA security of $\Pi_M$:

### Construction of $\mathcal{A}_M$

1. $\mathcal{A}_M$ receives $k_M$ and access to a MAC signing oracle $\mathcal{O}_{\mathsf{Tag}}(\cdot) = \mathsf{Tag}_{k_M}(\cdot)$.
2. $\mathcal{A}_M$ generates $k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda)$.
3. $\mathcal{A}_M$ simulates the EtM encryption oracle for $\mathcal{A}$:
   - On query $m$ from $\mathcal{A}$:
     - $\mathcal{A}_M$ computes $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
     - $\mathcal{A}_M$ queries $c$ to its signing oracle to get $\tau \leftarrow \mathsf{Tag}_{k_M}(c)$.
     - $\mathcal{A}_M$ returns $(c, \tau)$ to $\mathcal{A}$.
4. When $\mathcal{A}$ outputs a ciphertext $(c^*, \tau^*)$, $\mathcal{A}_M$ outputs $(c^*, \tau^*)$ as its forgery against $\Pi_M$.

### Correctness of the Reduction

For $\mathcal{A}$ to win the INT-CTXT game, it must produce $(c^*, \tau^*)$ such that:

1. $\mathsf{Vfy}_{k_M}(c^*, \tau^*) = 1$ (valid verification), **and**
2. $c^*$ was not returned by the EtM encryption oracle.

For the EtM encryption oracle, each returned $c$ is of the form $\mathsf{Enc}_{k_E}(m)$ for some queried message $m$, and the associated tag is $\mathsf{Tag}_{k_M}(c)$. In $\mathcal{A}_M$'s simulation, the tags are exactly the outputs of its signing oracle, so the simulation is perfect.

Thus, if $\mathcal{A}$ forges, then $\tau^*$ is a valid MAC on $c^*$, and $c^*$ was never output by the EtM oracle. But the EtM oracle only outputs $c$ values for which $\mathcal{A}_M$ queried its signing oracle. Therefore, $c^*$ was never queried to $\mathcal{A}_M$'s signing oracle, and $(c^*, \tau^*)$ is a valid EUF-CMA forgery for $\Pi_M$.

Hence:

$$\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi_{\text{EtM}}}(\mathcal{A}) \;=\; \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M)$$

---

## 5. Putting It All Together

From Part I and Part II:

$$\mathsf{Adv}^{\mathsf{ae}}_{\Pi_{\text{EtM}}}(\mathcal{A}) \;=\; \max\Bigl\{\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_{\text{EtM}}}(\mathcal{A}),\;\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi_{\text{EtM}}}(\mathcal{A})\Bigr\}$$

$$\leq\; \max\Bigl\{\, q \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M') + \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_E}(\mathcal{A}_E),\;\mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M) \,\Bigr\}$$

$$\leq\; q \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M') \;+\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_E}(\mathcal{A}_E) \;+\; \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A}_M)$$

Since $\Pi_E$ is IND-CPA secure and $\Pi_M$ is EUF-CMA secure, all three terms on the right-hand side are negligible functions of $\lambda$. Therefore, $\mathsf{Adv}^{\mathsf{ae}}_{\Pi_{\text{EtM}}}(\mathcal{A})$ is negligible for any PPT adversary $\mathcal{A}$.

### Resource Accounting

- $\mathcal{A}_E$ runs in time approximately equal to $\mathcal{A}$'s time plus one encryption evaluation per query and the cost of generating random tags.
- $\mathcal{A}_M'$ and $\mathcal{A}_M$ each run in time approximately equal to $\mathcal{A}$'s time plus one encryption evaluation per query and one MAC evaluation per query.
- All reductions make at most $q$ queries, the same as $\mathcal{A}$.

### Conclusion

EtM is generically AE-secure: the proof makes **no assumptions** about the structure of $\Pi_E$ beyond IND-CPA security, and no assumptions about $\Pi_M$ beyond EUF-CMA security. This is in stark contrast to MtE and E&M, which fail for certain admissible choices of components (as shown in Question C for E&M, and similarly MtE requires CCA-secure encryption).
