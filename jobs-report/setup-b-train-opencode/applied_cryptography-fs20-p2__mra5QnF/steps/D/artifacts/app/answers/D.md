# Problem 2, Question D — Sketch Proof of Generic Security of EtM

## Assumptions

We prove that the **Encrypt-then-MAC (EtM)** composition is generically secure under the following two assumptions:

1. **The underlying encryption scheme** $\mathcal{SE} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ is **IND-CPA secure**.
2. **The underlying MAC scheme** $\mathcal{MAC} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ is **EUF-CMA secure** (existentially unforgeable under chosen-message attacks).

No assumptions are made about the internal structure of either primitive. The proof holds for *any* IND-CPA secure $\mathcal{SE}$ and *any* EUF-CMA secure $\mathcal{MAC}$, which is the definition of **generic security**.

---

## Recap of the EtM Construction

The EtM scheme $\mathcal{AE}_{\text{EtM}}$ is defined as follows:

- **KeyGen:** $(k_E, k_M) \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda)$.
- **Enc**$_{(k_E, k_M)}(M)$: Compute $C \leftarrow \mathsf{Enc}_{k_E}(M)$, then $\tau \leftarrow \mathsf{Tag}_{k_M}(C)$. Output $(C, \tau)$.
- **Dec**$_{(k_E, k_M)}(C, \tau)$: First verify $\mathsf{Vfy}_{k_M}(C, \tau)$. If it fails, output $\bot$. Otherwise, output $\mathsf{Dec}_{k_E}(C)$.

---

## Proof Overview

We establish AE security by proving two lemmas:

- **Lemma 1 (INT-CTXT):** EtM is INT-CTXT secure under the EUF-CMA assumption on the MAC.
- **Lemma 2 (IND-CPA):** EtM is IND-CPA secure under the IND-CPA assumption on the encryption and the EUF-CMA assumption on the MAC.

By the union bound, the combined AE advantage is the sum of the two individual advantages, both of which are negligible. Hence EtM is AE-secure.

---

## Lemma 1 — INT-CTXT Security

**Claim.** If $\mathcal{MAC}$ is EUF-CMA secure, then $\mathcal{AE}_{\text{EtM}}$ is INT-CTXT secure, with

$$
\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \leq \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}).
$$

### Proof Sketch

Suppose an adversary $\mathcal{A}$ wins the INT-CTXT game against $\mathcal{AE}_{\text{EtM}}$ by producing a valid forgery $(C^\star, \tau^\star)$. By the win condition:

1. $\mathsf{Dec}(C^\star, \tau^\star) \neq \bot$, meaning $\mathsf{Vfy}_{k_M}(C^\star, \tau^\star) = 1$ and $\mathsf{Dec}_{k_E}(C^\star) \neq \bot$.
2. $(C^\star, \tau^\star)$ is *fresh*: $C^\star$ was never returned by the encryption oracle.

In particular, $\mathsf{Vfy}_{k_M}(C^\star, \tau^\star) = 1$ means $(C^\star, \tau^\star)$ is a valid MAC tag for the message $C^\star$. Since $C^\star$ was never encrypted (and thus never queried to the MAC tag oracle), this is a valid **EUF-CMA forgery** for the MAC.

### Reduction

We build a MAC adversary $\mathcal{B}$ that breaks EUF-CMA of $\mathcal{MAC}$:

1. $\mathcal{B}$ receives a MAC verification key and tag oracle $\mathcal{T}(\cdot)$ from its own challenger.
2. $\mathcal{B}$ independently generates $k_E \leftarrow \mathsf{KGen}_E(1^\lambda)$.
3. When $\mathcal{A}$ queries the EtM encryption oracle on message $M$, $\mathcal{B}$ computes $C = \mathsf{Enc}_{k_E}(M)$, queries $\tau = \mathcal{T}(C)$ from its oracle, and returns $(C, \tau)$ to $\mathcal{A}$.
4. When $\mathcal{A}$ outputs a forgery $(C^\star, \tau^\star)$, $\mathcal{B}$ outputs $(C^\star, \tau^\star)$ as its own MAC forgery.

The simulation is perfect: $\mathcal{B}$'s tag oracle queries exactly match the EtM encryption oracle queries, and the returned ciphertexts are identically distributed. If $\mathcal{A}$ wins, then $C^\star$ was never queried to $\mathcal{T}(\cdot)$ (since $\mathcal{A}$ only receives ciphertexts that $\mathcal{B}$ queried), so $(C^\star, \tau^\star)$ is a valid fresh forgery. Hence $\mathcal{B}$ succeeds with the same probability as $\mathcal{A}$.

∎

---

## Lemma 2 — IND-CPA Security

**Claim.** If $\mathcal{SE}$ is IND-CPA secure and $\mathcal{MAC}$ is EUF-CMA secure, then $\mathcal{AE}_{\text{EtM}}$ is IND-CPA secure, with

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \;\leq\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{SE}}(\mathcal{B}_1) \;+\; q \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}_2),
$$

where $q$ is the number of queries made by $\mathcal{A}$ (learning queries + the challenge query).

### Proof Sketch (Hybrid Argument)

We define a sequence of $q + 1$ games, indexed by $i \in \{0, 1, \ldots, q\}$, where each game specifies how tags are generated for the $q$ queries $(M_{0,j}, M_{1,j})$ for $j = 1, \ldots, q$ (the first $q-1$ are learning queries and the $q$-th is the challenge query). Let $b \xleftarrow{\$} \{0,1\}$ be fixed throughout.

- **Game $H_0$ (real):** For each query $j$, return $(C_j, \tau_j) = (\mathsf{Enc}_{k_E}(M_{b,j}), \mathsf{Tag}_{k_M}(C_j))$.
- **Game $H_q$ (ideal):** For each query $j$, return $(C_j, \tau_j) = (\mathsf{Enc}_{k_E}(M_{b,j}), r_j)$ where $r_j \xleftarrow{\$} \mathcal{T}$ independently.
- **Game $H_i$ (intermediate):** For $1 \leq i \leq q-1$, the first $i$ queries use random tags and the remaining $q - i$ queries use real tags. Specifically, for $j \leq i$, return $(C_j, r_j)$; for $j > i$, return $(C_j, \mathsf{Tag}_{k_M}(C_j))$.

Note that $H_0$ is the real game and $H_q$ is the ideal game. We prove:

**(a)** Each transition $H_{i-1} \to H_i$ is secure under EUF-CMA of the MAC.
**(b)** In $H_q$, the adversary's advantage is bounded by the IND-CPA advantage of $\mathcal{SE}$.

---

### Transition $H_{i-1} \to H_i$: Reduction to EUF-CMA

The only difference between $H_{i-1}$ and $H_i$ is in the $i$-th query: in $H_{i-1}$ it uses a real tag $\mathsf{Tag}_{k_M}(C_i)$, while in $H_i$ it uses a random tag $r_i \xleftarrow{\$} \mathcal{T}$.

We build a MAC adversary $\mathcal{B}_i$ that distinguishes these two games:

1. $\mathcal{B}_i$ picks a random **target index** $j \in \{1, \ldots, q\}$.
2. $\mathcal{B}_i$ runs $\mathcal{A}$ and simulates the game:
   - For queries $1, \ldots, j-1$: $\mathcal{B}_i$ computes $C_k = \mathsf{Enc}_{k_E}(M_{b,k})$ and queries the real tag oracle to get $\tau_k = \mathcal{T}(C_k)$, then returns $(C_k, \tau_k)$.
   - For query $j$: $\mathcal{B}_i$ computes $C_j = \mathsf{Enc}_{k_E}(M_{b,j})$ and queries $\tau_j = \mathcal{T}(C_j)$ from the oracle, then returns $(C_j, \tau_j)$.
   - For queries $j+1, \ldots, q$: $\mathcal{B}_i$ computes $C_k = \mathsf{Enc}_{k_E}(M_{b,k})$ and returns $(C_k, r_k)$ with $r_k \xleftarrow{\$} \mathcal{T}$.
3. When $\mathcal{A}$ outputs a bit $b'$, $\mathcal{B}_i$ uses this to guess whether it is interacting with $H_{j-1}$ or $H_j$.

The advantage of $\mathcal{B}_i$ in distinguishing the real tag oracle from a random function (for the $j$-th query) is related to the advantage of distinguishing $H_{j-1}$ from $H_j$. Specifically:

- If the tag oracle returns a **real** tag, $\mathcal{B}_i$ perfectly simulates $H_{j-1}$.
- If the tag oracle returns a **random** value for a fresh query, $\mathcal{B}_i$ perfectly simulates $H_j$.

Since $\mathcal{B}_i$ picks $j$ uniformly from $\{1, \ldots, q\}$, and since $C_j$ was never queried to the tag oracle before query $j$ (each ciphertext $C_k = \mathsf{Enc}_{k_E}(M_{b,k})$ is fresh — we assume injective encryption, or bound the collision probability by $1/2^n$), the tag oracle either returns $\mathsf{Tag}_{k_M}(C_j)$ (real game) or a random value.

The adversary $\mathcal{B}_i$ can extract a MAC forgery: upon receiving the tag $\tau_j = \mathcal{T}(C_j)$ for query $j$, if $\mathcal{A}$ outputs that its view suggests a "real" tag, $\mathcal{B}_i$ outputs $(C_j, \tau_j)$ as a forgery. Since $C_j$ was queried to the tag oracle exactly once (as the $j$-th query), it was never queried before, making $(C_j, \tau_j)$ a valid fresh forgery.

The probability that $\mathcal{B}_i$ picks the right target index is $1/q$. Therefore:

$$
\left| \Pr[H_{i-1}] - \Pr[H_i] \right| \leq q \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}_i).
$$

Summing over all $q$ transitions:

$$
\left| \Pr[H_0] - \Pr[H_q] \right| \leq q \cdot \max_i \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}_i).
$$

---

### In Game $H_q$: Reduction to IND-CPA

In $H_q$, the view of $\mathcal{A}$ consists of $(C_1, r_1), \ldots, (C_q, r_q)$, where the $C_j = \mathsf{Enc}_{k_E}(M_{b,j})$ are real encryptions and the $r_j$ are independent random tags from $\mathcal{T}$.

Since the tags $r_j$ are uniformly random and independent of everything else, they reveal **zero information** about $b$. The only channel through which $b$ could leak is through the ciphertexts $(C_1, \ldots, C_q)$. But these are encryptions of $M_{b,j}$ under the IND-CPA secure scheme $\mathcal{SE}$. Therefore:

$$
\left| \Pr[\mathcal{A} \text{ guesses } b \text{ in } H_q] - \tfrac{1}{2} \right| \leq \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{SE}}(\mathcal{B}_1).
$$

More formally, we build an adversary $\mathcal{B}_1$ against the IND-CPA security of $\mathcal{SE}$:

1. $\mathcal{B}_1$ receives a challenge encryption oracle $\mathcal{O}(\cdot)$ from its IND-CPA challenger.
2. $\mathcal{B}_1$ runs $\mathcal{A}$: for each query $(M_{0,j}, M_{1,j})$, $\mathcal{B}_1$ queries $\mathcal{O}$ to get $C_j$, generates random tags $r_j \xleftarrow{\$} \mathcal{T}$, and returns $(C_j, r_j)$ to $\mathcal{A}$.
3. When $\mathcal{A}$ outputs $b'$, $\mathcal{B}_1$ outputs $b'$ as its own guess.

This simulation is perfect for $H_q$. Since $\mathcal{B}_1$ has advantage at most $\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{SE}}(\mathcal{B}_1)$, we have:

$$
\left| \Pr[H_q] - \tfrac{1}{2} \right| \leq \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{SE}}(\mathcal{B}_1).
$$

---

### Combining

By the triangle inequality:

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \;=\; \left| \Pr[H_0] - \tfrac{1}{2} \right| \;\leq\; \left| \Pr[H_0] - \Pr[H_q] \right| + \left| \Pr[H_q] - \tfrac{1}{2} \right|
$$

$$
\leq\; q \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}_2) \;+\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{SE}}(\mathcal{B}_1).
$$

∎

---

## Lemma 3 — Full AE Security (IND-CCA)

**Claim.** EtM achieves IND-CCA (and thus full AE) security under the same assumptions: $\mathcal{SE}$ is IND-CPA and $\mathcal{MAC}$ is EUF-CMA.

### Key Insight

EtM is special among the three compositions because the **decryption oracle itself is effectively empty** in the IND-CCA game. The decryption algorithm checks $\mathsf{Vfy}_{k_M}(C, \tau)$ before decrypting. Since the MAC is EUF-CMA, an adversary cannot produce a valid tag for any ciphertext $C$ that it has not received from the encryption oracle. Therefore:

- Any decryption query $(C, \tau)$ with an invalid tag is rejected ($\bot$) — no information leaks.
- Any decryption query with a valid tag on a *new* ciphertext $C$ would require a MAC forgery — impossible by EUF-CMA.
- The only useful decryption queries are on previously seen ciphertexts, which the adversary already knows.

Thus, the decryption oracle provides no advantage to the adversary beyond what it could achieve with the encryption oracle alone. The EtM scheme effectively elevates IND-CPA + EUF-CMA to IND-CCA.

Formally:

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cca}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \;\leq\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{SE}}(\mathcal{B}_1) \;+\; \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}_2) \;+\; q_D \cdot \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}_3),
$$

where $q_D$ is the number of decryption queries. In practice, $q_D$ successful decryption queries would require $q_D$ MAC forgeries, making the bound essentially the same as the IND-CPA bound.

---

## Conclusion: Generic Security

The proof establishes that for **every** IND-CPA secure encryption scheme $\mathcal{SE}$ and **every** EUF-CMA secure MAC scheme $\mathcal{MAC}$:

$$
\mathsf{Adv}^{\mathsf{ae}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \;\leq\; \mathsf{negl}(\lambda).
$$

The reductions $\mathcal{B}_1, \mathcal{B}_2, \mathcal{B}_3$ use only black-box access to the component primitives (encryption, MAC tag oracle, MAC verification oracle). No structural properties of $\mathcal{SE}$ or $\mathcal{MAC}$ are exploited. This is the definition of **generic security**.

The core insight: because EtM authenticates the **ciphertext** (not the plaintext), it binds the MAC to the encrypted representation. This prevents the tag from leaking plaintext information (as in E&M) and ensures that any tampering is detected before decryption (as in MtE, which requires stronger encryption assumptions). The security reduction is clean, tight, and compositionally sound.
