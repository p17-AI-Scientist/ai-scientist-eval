# Problem 2, Question D — Sketch Proof of Generic Security of EtM

## Statement of the Theorem

> **Theorem (Bellare–Namprete).** Let $\mathcal{E} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ be a symmetric encryption scheme and let $\mathcal{M} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ be a MAC scheme. Define the EtM composition $\Pi = \mathcal{E} \text{ EtM } \mathcal{M}$ as follows:
>
> - $\mathsf{KGen}(1^\lambda)$: $(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda)$, output $k = (k_E, k_M)$.
> - $\mathsf{Enc}_{(k_E, k_M)}(m)$: compute $c \leftarrow \mathsf{Enc}_{k_E}(m)$, then $t \leftarrow \mathsf{Tag}_{k_M}(c)$, output $(c, t)$.
> - $\mathsf{Dec}_{(k_E, k_M)}(c, t)$: if $\mathsf{Vfy}_{k_M}(c, t) = \text{false}$ output $\bot$; else output $\mathsf{Dec}_{k_E}(c)$.
>
> If $\mathcal{E}$ is **IND-CPA secure** and $\mathcal{M}$ is **SUF-CMA secure** (strongly unforgeable under chosen-message attacks), then $\Pi$ is **AE-secure**.

### Security Assumptions

The proof relies on two assumptions about the component schemes:

1. **$\mathcal{E}$ is IND-CPA secure:** No efficient adversary can distinguish encryptions of two equal-length plaintexts, i.e., $\forall \mathcal{A}$, $\mathsf{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{ind-cpa}}(\lambda)$ is negligible.

2. **$\mathcal{M}$ is SUF-CMA secure:** No efficient adversary, after making an adaptive polynomial number of tag queries, can produce a *valid, fresh* tag–message pair. Formally, for any $(c^*, t^*)$ output by the adversary, either $c^*$ was previously queried to the tag oracle, or $t^* \neq \mathsf{Tag}_{k_M}(c^*)$. For all efficient $\mathcal{A}$, $\mathsf{Adv}_{\mathcal{M}, \mathcal{A}}^{\text{suf-cma}}(\lambda)$ is negligible.

---

## Proof Sketch

By the composition theorem (Question A), it suffices to prove that $\Pi$ is both IND-CPA secure and INT-CTXT secure. We prove each property separately via reductions.

---

### Part 1: $\Pi$ Is IND-CPA Secure

**Claim.** If $\mathcal{E}$ is IND-CPA secure, then $\Pi = \mathcal{E} \text{ EtM } \mathcal{M}$ is IND-CPA secure. Moreover, for any adversary $\mathcal{A}$ against $\Pi$, there exists an adversary $\mathcal{B}$ against $\mathcal{E}$ such that:

$$\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cpa}}(\lambda) \;\leq\; \mathsf{Adv}_{\mathcal{E}, \mathcal{B}}^{\text{ind-cpa}}(\lambda).$$

**Proof.** Let $\mathcal{A}$ be an adversary that attacks the IND-CPA security of $\Pi$. We construct a reduction adversary $\mathcal{B}$ that uses $\mathcal{A}$ to attack the IND-CPA security of $\mathcal{E}$.

The reduction $\mathcal{B}$ works as follows:

1. $\mathcal{B}$ runs $\mathsf{KGen}_M(1^\lambda)$ to obtain a key $k_M$ (which it keeps secret).
2. $\mathcal{B}$ invokes $\mathcal{A}$. When $\mathcal{A}$ submits two equal-length messages $(m_0, m_1)$ to its IND-CPA challenge oracle, $\mathcal{B}$ forwards $(m_0, m_1)$ to its own IND-CPA oracle for $\mathcal{E}$.
3. $\mathcal{B}$ receives the challenge ciphertext $c^* \in \mathcal{C}$ from the oracle. (The oracle encrypts $m_b$ for a random bit $b$, but $\mathcal{B}$ does not know $b$.)
4. $\mathcal{B}$ computes $t^* \leftarrow \mathsf{Tag}_{k_M}(c^*)$ using the MAC key it generated.
5. $\mathcal{B}$ returns the pair $(c^*, t^*)$ to $\mathcal{A}$ and outputs whatever bit $\mathcal{A}$ outputs.

**Correctness of the reduction.** We claim that the view of $\mathcal{A}$ in this simulation is **identical** to the real IND-CPA game for $\Pi$:
- The pair $(c^*, t^*) = (\mathsf{Enc}_{k_E}(m_b), \mathsf{Tag}_{k_M}(\mathsf{Enc}_{k_E}(m_b)))$ has exactly the same distribution as a real EtM ciphertext of $m_b$.
- $\mathcal{B}$ never needs the IND-CPA oracle for $\mathcal{E}$ to generate the tag; it uses its own key $k_M$ to compute $\mathsf{Tag}_{k_M}(c^*)$ directly.

Therefore:

$$\Pr[\mathcal{A} \text{ wins in the real EtM game}] = \Pr[\mathcal{B} \text{ wins in the IND-CPA game for } \mathcal{E}].$$

It follows that:

$$\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cpa}}(\lambda) = \mathsf{Adv}_{\mathcal{E}, \mathcal{B}}^{\text{ind-cpa}}(\lambda).$$

Since $\mathcal{E}$ is IND-CPA secure, the right-hand side is negligible, hence so is $\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cpa}}(\lambda)$. ∎

**Key insight.** The tag in EtM is computed over the ciphertext $c$, not the plaintext. Since $\mathcal{B}$ knows the MAC key $k_M$, it can generate valid tags without any help from the encryption oracle. The tag therefore provides no *additional* information to $\mathcal{A}$ beyond what the ciphertext $c^*$ already contains. The IND-CPA security of $\mathcal{E}$ is preserved.

---

### Part 2: $\Pi$ Is INT-CTXT Secure

**Claim.** If $\mathcal{M}$ is SUF-CMA secure, then $\Pi = \mathcal{E} \text{ EtM } \mathcal{M}$ is INT-CTXT secure. Moreover, for any adversary $\mathcal{A}$ against $\Pi$, there exists an adversary $\mathcal{B}$ against $\mathcal{M}$ such that:

$$\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{int-ctxt}}(\lambda) \;\leq\; \mathsf{Adv}_{\mathcal{M}, \mathcal{B}}^{\text{suf-cma}}(\lambda).$$

**Proof.** Let $\mathcal{A}$ be an adversary that attacks the INT-CTXT security of $\Pi$. We construct a reduction adversary $\mathcal{B}$ that uses $\mathcal{A}$ to forge a tag for $\mathcal{M}$ in the SUF-CMA game.

The reduction $\mathcal{B}$ works as follows:

1. $\mathcal{B}$ runs $\mathsf{KGen}_E(1^\lambda)$ to obtain a key $k_E$ (which it keeps secret).
2. $\mathcal{B}$ invokes $\mathcal{A}$. $\mathcal{A}$ has access to an encryption oracle $\mathsf{Enc}_{(k_E, k_M)}(\cdot)$ of $\Pi$. $\mathcal{B}$ simulates this oracle using its SUF-CMA tag oracle $\mathcal{O}_{\text{tag}}(\cdot)$ for $\mathcal{M}$:
   - When $\mathcal{A}$ queries the EtM encryption oracle on a message $m$:
     - $\mathcal{B}$ computes $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
     - $\mathcal{B}$ queries $\mathcal{O}_{\text{tag}}(c)$ to obtain $t = \mathsf{Tag}_{k_M}(c)$.
     - $\mathcal{B}$ returns $(c, t)$ to $\mathcal{A}$.
3. $\mathcal{A}$ eventually outputs a candidate forgery $(c^*, t^*)$.
4. $\mathcal{B}$ checks: if $c^*$ was among the ciphertexts $\{c_1, \ldots, c_q\}$ previously returned to $\mathcal{A}$ (i.e., the set of inputs $\mathcal{B}$ sent to its tag oracle), then $\mathcal{B}$ aborts and outputs $\bot$. Otherwise, $\mathcal{B}$ outputs $(c^*, t^*)$ as its own forgery against $\mathcal{M}$.

**Correctness of the reduction.** We analyze why a successful forgery by $\mathcal{A}$ yields a successful forgery by $\mathcal{B}$:

- **Simulation is perfect.** $\mathcal{B}$ generates a real encryption key $k_E$ and uses it consistently. For each query $m_i$, $\mathcal{B}$ computes the real ciphertext $c_i = \mathsf{Enc}_{k_E}(m_i)$ and obtains the correct tag $t_i = \mathsf{Tag}_{k_M}(c_i)$ from its tag oracle. Therefore, the responses $(c_i, t_i)$ returned to $\mathcal{A}$ are distributed exactly as in a real EtM encryption oracle. The tag key $k_M$ is unknown to $\mathcal{B}$, but it never needs it — it gets tags from its oracle.
- **The forgery condition transfers.** The adversary $\mathcal{A}$ wins the INT-CTXT game if it outputs $(c^*, t^*)$ such that:
  1. $\mathsf{Vfy}_{k_M}(c^*, t^*) = \text{true}$ (the tag is valid), and
  2. $c^* \notin \{c_1, \ldots, c_q\}$ (the ciphertext is fresh, not previously returned).
  
  By construction, $\{c_1, \ldots, c_q\}$ is exactly the set of messages queried to the tag oracle $\mathcal{O}_{\text{tag}}$. Therefore, condition (2) means that $\mathcal{B}$ queried its tag oracle on $c^*$ and received a *different* tag — i.e., $t^* \neq \mathsf{Tag}_{k_M}(c^*)$ while $\mathsf{Vfy}_{k_M}(c^*, t^*) = \text{true}$. This is exactly the definition of a successful SUF-CMA forgery.

Thus:

$$\Pr[\mathcal{A} \text{ forges in the EtM game}] \;=\; \Pr[\mathcal{B} \text{ forges in the SUF-CMA game for } \mathcal{M}],$$

which gives $\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{int-ctxt}}(\lambda) = \mathsf{Adv}_{\mathcal{M}, \mathcal{B}}^{\text{suf-cma}}(\lambda)$. Since $\mathcal{M}$ is SUF-CMA secure, this advantage is negligible. ∎

**Key insight.** The ciphertext $c$ serves as the *message* for the MAC. The reduction can produce any $c$ it wishes (by choosing the corresponding plaintext and encrypting with $k_E$), so it can perfectly simulate the encryption oracle using only its tag oracle. A fresh ciphertext $c^*$ in the EtM game corresponds to a fresh message for the MAC, so a valid forgery in EtM directly yields a valid SUF-CMA forgery.

---

### Conclusion

Combining Parts 1 and 2 with the composition theorem:

$$\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{ae}}(\lambda) \;\leq\; \mathsf{Adv}_{\Pi, \mathcal{A}_{\text{cpa}}}^{\text{ind-cpa}}(\lambda) + \mathsf{Adv}_{\Pi, \mathcal{A}_{\text{ctxt}}}^{\text{int-ctxt}}(\lambda) \;\leq\; \mathsf{Adv}_{\mathcal{E}, \mathcal{B}_1}^{\text{ind-cpa}}(\lambda) + \mathsf{Adv}_{\mathcal{M}, \mathcal{B}_2}^{\text{suf-cma}}(\lambda).$$

Both terms on the right are negligible under the stated assumptions, hence the total advantage is negligible. Therefore, $\Pi = \mathcal{E} \text{ EtM } \mathcal{M}$ is generically AE-secure. ∎

---

## Summary Table

| Property | Assumption | Reduction Target |
|----------|-----------|-----------------|
| IND-CPA of EtM | $\mathcal{E}$ is IND-CPA | Reduction uses $\mathcal{B}$ against $\mathcal{E}$; generates tags with its own $k_M$ |
| INT-CTXT of EtM | $\mathcal{M}$ is SUF-CMA | Reduction uses $\mathcal{B}$ against $\mathcal{M}$; generates ciphertexts with its own $k_E$ |
| AE-Of EtM | Both above | Composition of the two reductions |

**Why EtM works where E&M fails:** In EtM, the tag is computed on the *ciphertext*, so the reduction for IND-CPA can generate tags using its own key without knowing the plaintext. In E&M, the tag is computed on the *plaintext*, so the reduction cannot generate valid tags without the plaintext — and the plaintext is hidden by the challenge. This is why E&M is not generically secure.

---

## References

1. M. Bellare and A. Namprete, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 571–587, 2000.
2. M. Bellare, "Introduction to Modern Cryptography," Chapter 8 (Authenticated Encryption), 2006.
3. C. Paar and J. Pelzl, *Understanding Cryptography: A Textbook for Students and Practitioners*, Springer, 2010, Section 10.3.1.
