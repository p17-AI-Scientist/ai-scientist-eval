# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question D: Sketch Proof of Generic Security for Encrypt-then-MAC (EtM)

---

### 0. Security Assumptions

The proof relies on two assumptions about the component schemes:

1. **IND-CPA security of the encryption scheme** $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$: No efficient adversary can distinguish encryptions of two equal-length messages with non-negligible advantage.

2. **SUF-CMA security of the MAC scheme** $\Pi_M = (\text{KGen}_M, \text{Tag}_M, \text{Vfy}_M)$: No efficient adversary can produce a valid tag on a *new* message (one not previously queried to the tag oracle) with non-negligible advantage.

We also assume that the MAC is **deterministic**, so $\text{Vfy}_M(c, \text{Tag}_M(c)) = \text{accept}$ for all $c$ — no false negatives.

---

### 1. Theorem Statement

> **Theorem (Generic Security of EtM).** Let $\Pi_E$ be an IND-CPA secure encryption scheme and let $\Pi_M$ be a SUF-CMA secure deterministic MAC scheme. Then the EtM composition

$$
\begin{aligned}
\text{EtM.Enc}_{(k_E, k_M)}(m) &\;=\; \big(\, \text{Enc}_E(m),\; \text{Tag}_M(\text{Enc}_E(m))\, \big) \\
\text{EtM.Dec}_{(k_E, k_M)}(c, t) &\;=\; \begin{cases}
\text{Dec}_E(c) & \text{if } \text{Vfy}_M(c, t) = \text{accept} \\
\bot & \text{otherwise}
\end{cases}
\end{aligned}
$$

is an AE-secure scheme. Moreover, for every AE adversary $\mathcal{A}$, there exist adversaries $\mathcal{A}_{\text{ind-cpa}}$ and $\mathcal{A}_{\text{suf-cma}}$ such that:

$$
\text{Adv}^{\text{ae}}_{\text{EtM}}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_{\text{ind-cpa}}) \;+\; \text{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{A}_{\text{suf-cma}}),
$$

where the resources of $\mathcal{A}_{\text{ind-cpa}}$ and $\mathcal{A}_{\text{suf-cma}}$ are efficiently bounded by those of $\mathcal{A}$.

---

### 2. Proof Sketch (Game Hopping)

Let $\mathcal{A}$ be an adversary against the AE security of EtM. We define a sequence of games $G_0, G_1, G_2$ and bound the distinguishing advantage between successive games.

---

#### Game 0 (Real AE Game)

The real EtM authenticated-encryption game:

1. **Setup:** Challenger picks $b \xleftarrow{\$} \{0, 1\}$ and $(k_E, k_M) \xleftarrow{\$} \text{KGen}$.
2. **LoR oracle** $\text{LoR}(m_0, m_1)$: returns $\big(\text{Enc}_E(m_b),\; \text{Tag}_M(\text{Enc}_E(m_b))\big)$.
3. **Dec oracle** $\text{Dec}(c, t)$: returns $\text{Dec}_E(c)$ if $\text{Vfy}_M(c, t) = \text{accept}$, else $\bot$.
4. **Finish:** $\mathcal{A}$ outputs a bit $b'$.

The IND-CPA advantage in this game is $|\Pr[b' = b] - 1/2|$.  
The INT-CTXT advantage is the probability that $\mathcal{A}$ produces a fresh valid ciphertext $(c^*, t^*)$ with $\text{Vfy}_M(c^*, t^*) = \text{accept}$.

$$
\text{Adv}^{\text{ae}}_{\text{EtM}}(\mathcal{A}) = \max\left\{\, \big|\Pr[b' = b] - \tfrac{1}{2}\big|,\; \Pr[\text{fresh valid forgery}] \,\right\}.
$$

---

#### Game 1 (Replace LoR Encryption with a Fixed Message)

Game 1 is identical to Game 0, except the LoR oracle always returns:

$$
\big(\, \text{Enc}_E(0^{|m_0|}),\; \text{Tag}_M(\text{Enc}_E(0^{|m_0|}))\, \big)
$$

**regardless of the secret bit $b$.** The Dec oracle is unchanged.

**Claim:** $|\Pr[\mathcal{A} \text{ wins in } G_0] - \Pr[\mathcal{A} \text{ wins in } G_1]| \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_1)$.

**Proof of claim (reduction):** Construct adversary $\mathcal{A}_1$ against the IND-CPA security of $\Pi_E$:

- $\mathcal{A}_1$ receives the IND-CPA challenge from the $\Pi_E$ challenger (with secret bit $b_E$, key $k_E$) and is given $k_M$ (since $\mathcal{A}_1$ only needs to break encryption security).
- $\mathcal{A}_1$ runs $\mathcal{A}$ and simulates both oracles:
  - **LoR oracle:** For each query $(m_0, m_1)$, $\mathcal{A}_1$ forwards it to its own IND-CPA LoR challenger, receives ciphertext $c$, computes $t = \text{Tag}_M(c)$ (using $k_M$), and returns $(c, t)$ to $\mathcal{A}$. This simulation is perfect: when $b_E = 0$, $\mathcal{A}$ sees $(\text{Enc}_E(m_0), \text{Tag}_M(\text{Enc}_E(m_0)))$; when $b_E = 1$, it sees $(\text{Enc}_E(m_1), \text{Tag}_M(\text{Enc}_E(m_1)))$.
  - **Dec oracle:** For each query $(c, t)$, $\mathcal{A}_1$ forwards it to its own Dec oracle (which has access to $k_E$ and thus knows $c$ and the MAC key $k_M$ for verification) and returns the result to $\mathcal{A}$.
- $\mathcal{A}_1$ outputs whatever bit $\mathcal{A}$ outputs.

The simulation is perfect, so $\mathcal{A}_1$ achieves exactly the same distinguishing advantage as $\mathcal{A}$ between $G_0$ and $G_1$. Since $\mathcal{A}_1$ makes the same number of queries and runs in time $t + O(q \cdot \text{Tag}_M\text{-cost})$, we have:

$$
|\Pr[b' = b \text{ in } G_0] - \Pr[b' = b \text{ in } G_1]| \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_1).
$$

---

#### Game 2 (Abort on Fresh Valid Forgery)

In Game 2, we add an explicit `bad` flag that is set when $\mathcal{A}$ produces a forgery (an output $(m^*, (c^*, t^*))$ with $\text{Vfy}_M(c^*, t^*) = \text{accept}$ and $(m^*, (c^*, t^*))$ not previously returned by the LoR oracle). If the `bad` flag is set, the game records a win for the INT-CTXT attacker.

The INT-CTXT advantage in this game is $\Pr[\text{`bad` flag set}]$, which is the probability that $\mathcal{A}$ produces a fresh valid ciphertext.

**Claim:** $\Pr[\text{`bad` flag set in } G_2] \leq \text{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{A}_2)$.

**Proof of claim (reduction):** Construct adversary $\mathcal{A}_2$ against the SUF-CMA security of $\Pi_M$:

- $\mathcal{A}_2$ receives the SUF-CMA challenge from the $\Pi_M$ challenger (with key $k_M$ and tag oracle $\text{Tag}_M$) and is given $k_E$.
- $\mathcal{A}_2$ runs $\mathcal{A}$ and simulates both oracles:
  - **LoR oracle:** For each query $(m_0, m_1)$, $\mathcal{A}_2$ ignores $b$ (this oracle is only needed for the IND-CPA part of the combined game), computes $c = \text{Enc}_E(m_0)$, queries $\text{Tag}_M(c)$ to obtain $t = \text{Tag}_M(c)$, and returns $(c, t)$ to $\mathcal{A}$. This perfectly simulates EtM encryption.
  - **Dec oracle:** For each query $(c, t)$, $\mathcal{A}_2$ checks $\text{Vfy}_M(c, t)$ using $k_M$. If valid, returns $\text{Dec}_E(c)$ (using $k_E$). Otherwise returns $\bot$.
- When $\mathcal{A}$ outputs $(m^*, (c^*, t^*))$, $\mathcal{A}_2$ checks: is $\text{Vfy}_M(c^*, t^*) = \text{accept}$? If yes, $\mathcal{A}_2$ outputs $(c^*, t^*)$ as its own forgery for $\Pi_M$.

**Correctness of reduction:** Suppose $\mathcal{A}$ produces a fresh valid forgery $(m^*, (c^*, t^*))$:
- Valid: $\text{Vfy}_M(c^*, t^*) = \text{accept}$.
- Fresh: $(m^*, (c^*, t^*))$ was not returned by any Enc oracle query.
- Since $\mathcal{A}_2$ knows $k_E$, it can verify that $m^* = \text{Dec}_E(c^*)$.
- If $c^*$ were among the ciphertexts $\{c_i\}$ returned by the Enc oracle (where each $c_i = \text{Enc}_E(m_i)$), then $t^* = \text{Tag}_M(c^*) = \text{Tag}_M(c_i) = t_i$ (since the MAC is deterministic and correct). But then $m^* = \text{Dec}_E(c^*) = \text{Dec}_E(c_i) = m_i$, meaning $(m^*, (c^*, t^*)) = (m_i, (c_i, t_i))$ was returned by the Enc oracle, contradicting "fresh."
- Therefore $c^* \notin \{c_1, \ldots, c_q\}$, meaning $\mathcal{A}_2$ never queried $c^*$ to its tag oracle. Since $\text{Vfy}_M(c^*, t^*) = \text{accept}$, the pair $(c^*, t^*)$ is a valid forgery.

Thus $\mathcal{A}_2$ produces a valid forgery whenever $\mathcal{A}$ produces a fresh valid forgery, and $\mathcal{A}_2$ makes at most $q$ tag queries with running time $t + O(q \cdot \text{Tag}_M\text{-cost} + q \cdot \text{Enc}_E\text{-cost})$. Hence:

$$
\Pr[\text{`bad` flag in } G_2] \leq \text{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{A}_2).
$$

Note that in $G_2$, the LoR oracle still returns encryptions of a fixed message (as in $G_1$), and the `bad` flag correctly records any forgery. The adversary's view remains independent of $b$ while the `bad` flag is not set.

---

### 3. Combining the Bounds

We bound the IND-CPA and INT-CTXT advantages separately.

**IND-CPA bound.** By the triangle inequality:

$$
\begin{aligned}
\big|\Pr[b' = b \text{ in } G_0] - \tfrac{1}{2}\big|
&\leq \big|\Pr[b' = b \text{ in } G_0] - \Pr[b' = b \text{ in } G_1]\big| + \big|\Pr[b' = b \text{ in } G_1] - \tfrac{1}{2}\big| \\
&\leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_1) + 0 \\
&= \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_1)
\end{aligned}
$$

The second term vanishes because in $G_1$, the LoR oracle output is deterministic and independent of $b$ (all outputs are encryptions of a fixed message), so $\Pr[b' = b \text{ in } G_1] = 1/2$.

**INT-CTXT bound.** The probability of a successful forgery is the same in $G_0$ and $G_1$ (the `bad` flag and the forgery condition do not depend on $b$). In $G_1$, the LoR oracle always returns encryptions of a fixed message. Any fresh valid forgery $(c^*, t^*)$ produced by $\mathcal{A}$ requires forging a MAC tag on a new ciphertext. By the reduction $\mathcal{A}_2$:

$$
\Pr[\text{fresh valid forgery in } G_0] = \Pr[\text{fresh valid forgery in } G_1] \leq \text{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{A}_2).
$$

**Conclusion.** Combining both bounds:

$$
\text{Adv}^{\text{ae}}_{\text{EtM}}(\mathcal{A}) = \max\left\{\, \big|\Pr[b' = b \text{ in } G_0] - \tfrac{1}{2}\big|,\; \Pr[\text{fresh valid forgery in } G_0] \,\right\} \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_1) + \text{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{A}_2).
$$

Since $\Pi_E$ is IND-CPA secure and $\Pi_M$ is SUF-CMA secure, both terms on the right-hand side are negligible. Therefore $\text{Adv}^{\text{ae}}_{\text{EtM}}(\mathcal{A})$ is negligible for all efficient $\mathcal{A}$, establishing that EtM is AE-secure.

Because the proof treats $\Pi_E$ and $\Pi_M$ as black-box primitives and holds for *any* IND-CPA encryption scheme and *any* SUF-CMA MAC scheme, the security of EtM is **generic**.

---

### Summary of the Game Hops

| Game | Description | Bound |
|------|-------------|-------|
| $G_0$ | Real EtM game with secret bit $b$ | — |
| $G_1$ | LoR encrypts a fixed message (independent of $b$) | $\leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_1)$ from $G_0$ |
| $G_2$ | INT-CTXT analysis: any forgery is a MAC forgery | $\leq \text{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{A}_2)$ from $G_1$ |

**Final bound:** $\text{Adv}^{\text{ae}}_{\text{EtM}}(\mathcal{A}) \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{A}_1) + \text{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{A}_2)$

This completes the proof sketch.
