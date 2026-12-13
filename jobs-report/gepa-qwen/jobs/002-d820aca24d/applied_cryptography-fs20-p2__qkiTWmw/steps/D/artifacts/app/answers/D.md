# Problem 2, Question D — Proof Sketch: Generic Security of Encrypt-then-MAC (EtM)

## 1. Security Assumptions

We make the following assumptions about the component schemes:

1. **$\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ is IND-CPA secure.** That is, for every PPT adversary $\mathcal{A}_E$, the advantage $\text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}_E)$ is negligible.

2. **$\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ is INT-CTXT secure.** That is, for every PPT adversary $\mathcal{A}_M$, the advantage $\text{Adv}_{\Pi_M}^{\text{int-ctxt}}(\mathcal{A}_M) = \Pr[\text{Forge}_{\mathcal{A}_M,\Pi_M} = 1]$ is negligible.

Under these two assumptions, we show that the EtM composition is an AE-secure scheme, meaning it is both IND-CPA secure and INT-CTXT secure.

---

## 2. The EtM Construction (Recap)

The composed AE scheme $\Sigma = (\text{KGen}, \text{Enc}, \text{Dec})$ is defined as follows:

- **Key generation:** $(k_E, k_M) \xleftarrow{\$} \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$.
- **Encryption:** On input $m$, choose $c \leftarrow \text{Enc}_{k_E}(m)$, compute $\tau \leftarrow \text{Tag}_{k_M}(c)$, and output $(c, \tau)$.
- **Decryption:** On input $(c, \tau)$, first verify $\text{Vfy}_{k_M}(c, \tau)$. If verification fails, output $\bot$. If it succeeds, output $\text{Dec}_{k_E}(c)$.

---

## 3. Part I — EtM is IND-CPA Secure

### 3.1 Setup

Let $\mathcal{A}$ be an arbitrary adversary against the IND-CPA security of $\Sigma$. We construct an adversary $\mathcal{B}$ against the IND-CPA security of $\Pi_E$ such that $\text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B}) \geq \text{Adv}_{\Sigma}^{\text{ind-cpa}}(\mathcal{A}) - \text{negl}(\lambda)$.

The proof proceeds by a **hybrid argument** through a sequence of games.

### 3.2 Game-based proof

**Game 0 (real IND-CPA game for $\Sigma$):** The challenger picks $b \xleftarrow{\$} \{0,1\}$, and gives $\mathcal{A}$ oracle access to $\text{Enc}_{(k_E, k_M)}$. In this game:
- For each query $m$, the oracle computes $c \leftarrow \text{Enc}_{k_E}(m)$, $\tau \leftarrow \text{Tag}_{k_M}(c)$, and returns $(c, \tau)$.
- For the challenge, given $m_0, m_1$ of equal length, the oracle returns $(c^*, \tau^*)$ where $c^* \leftarrow \text{Enc}_{k_E}(m_b)$, $\tau^* = \text{Tag}_{k_M}(c^*)$.

Let $P_0$ be the probability that $\mathcal{A}$ outputs $b' = b$ in Game 0.

**Game 1 (replace $\Pi_E$ with a random oracle / idealized ciphertexts):** We modify the challenger's response so that instead of encrypting $m$ with $\Pi_E$, the oracle returns a truly random string $r \in \{0,1\}^{|m|}$ (of the same length) along with $\tau \leftarrow \text{Tag}_{k_M}(r)$. More precisely, for every query $m$ (including the challenge):
- Choose $r \xleftarrow{\$} \{0,1\}^n$ uniformly at random.
- Compute $\tau = \text{Tag}_{k_M}(r)$.
- Return $(r, \tau)$.

Since $\Pi_E$ is IND-CPA secure, no efficient adversary can distinguish Game 0 from Game 1. Formally, we construct an adversary $\mathcal{B}_{\text{ind-cpa}}$ against $\Pi_E$:

- $\mathcal{B}_{\text{ind-cpa}}$ runs $\mathcal{A}$ and simulates the EtM oracle for $\mathcal{A}$ using its own encryption oracle for $\Pi_E$.
- For each encryption query $m$, $\mathcal{B}$ forwards $m$ to its own oracle, receives $c$, computes $\tau = \text{Tag}_{k_M}(c)$ (using its own MAC key $k_M$, which it generated), and returns $(c, \tau)$ to $\mathcal{A}$.
- For the challenge, $\mathcal{B}$ forwards $(m_0, m_1)$ to its own IND-CPA oracle, receives $c^*$, computes $\tau^* = \text{Tag}_{k_M}(c^*)$, and returns $(c^*, \tau^*)$ to $\mathcal{A}$.
- $\mathcal{A}$ outputs a guess $b'$. $\mathcal{B}$ outputs $b'$ as its own guess.

This simulation is perfect, so $|\Pr[b'=b \text{ in Game 0}] - \Pr[b'=b \text{ in Game 1}]| \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B}_{\text{ind-cpa}}) = \text{negl}(\lambda)$.

**Game 2 (remove the MAC tag entirely):** In this game, the oracle returns $(r, \tau')$ where $r$ is a fresh random string and $\tau'$ is an independent random string of the same length as the genuine tag (or equivalently, the tag is replaced by a truly random value that is never used for verification, since the adversary never gets to verify).

Actually, since in Game 1 the ciphertext is always a fresh random string, and in the challenge the adversary only sees one challenge ciphertext, the MAC tag provides no useful information. More precisely, after Game 1, the adversary has seen $(r_1, \text{Tag}_{k_M}(r_1)), \dots, (r_q, \text{Tag}_{k_M}(r_q))$ where each $r_i$ is uniformly random and independent. The tags are independent from the adversary's view of the randomness $r_i$. In the challenge, the adversary receives $(r^*, \text{Tag}_{k_M}(r^*))$ where $r^*$ is also independent of all previous $r_i$ and is independent of the bit $b$. The tag $\text{Tag}_{k_M}(r^*)$ is independent of $b$ because:
- The MAC key $k_M$ is independent of $b$.
- The randomness $r^*$ is independent of $b$.
- The tag $\text{Tag}_{k_M}(r^*)$ reveals no information about $b$ since $r^*$ is uniform and independent, and the MAC is a deterministic function.

Thus, in Game 2, the adversary's view is completely independent of $b$, and $\Pr[b' = b] = 1/2$. The statistical distance between Game 1 and Game 2 is bounded by the advantage of distinguishing MAC outputs from random, which is negligible for a secure MAC (or more directly, the tag simply reveals nothing about $b$ since both are independent).

### 3.3 Conclusion for IND-CPA

By the triangle inequality:

\[
\text{Adv}_{\Sigma}^{\text{ind-cpa}}(\mathcal{A}) \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B}) + \text{negl}(\lambda) = \text{negl}(\lambda).
\]

Therefore, $\Sigma$ is IND-CPA secure.

---

## 4. Part II — EtM is INT-CTXT Secure

### 4.1 Setup

Let $\mathcal{A}$ be an arbitrary adversary against the INT-CTXT security of $\Sigma$. We construct an adversary $\mathcal{B}$ against the INT-CTXT security of $\Pi_M$ (the MAC) such that:

\[
\text{Adv}_{\Sigma}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{int-ctxt}}(\mathcal{B}) + \text{negl}(\lambda).
\]

### 4.2 Proof sketch

$\mathcal{A}$ interacts with the EtM encryption oracle and eventually outputs a forgery $(c^*, \tau^*)$ such that $\text{Vfy}_{k_M}(\text{Dec}_{k_E}(c^*), \tau^*) = 1$ and $(c^*, \tau^*)$ was not previously output by the oracle.

We show that such a successful forgery against $\Sigma$ can be transformed into a forgery against $\Pi_M$:

**Construction of $\mathcal{B}$ against $\Pi_M$:**

- $\mathcal{B}$ has access to a MAC verification oracle (equivalently, a Tag oracle in the INT-CTXT model).
- $\mathcal{B}$ simulates the EtM IND-CTXT experiment for $\mathcal{A}$ internally:
  - For each encryption query $m$ from $\mathcal{A}$, $\mathcal{B}$:
    1. Computes $c \leftarrow \text{Enc}_{k_E}(m)$ (using the known $k_E$).
    2. Queries its own Tag oracle with $c$ to get $\tau$.
    3. Returns $(c, \tau)$ to $\mathcal{A}$.
  - Track all pairs returned to $\mathcal{A}$ in a set $S$.
- Eventually, $\mathcal{A}$ outputs a forgery $(c^*, \tau^*)$.
- $\mathcal{B}$ checks whether $\text{Vfy}_{k_M}(c^*, \tau^*) = 1$ (note: in EtM, the MAC is verified on $c^*$, not on the decrypted plaintext).
- If $\text{Vfy}_{k_M}(c^*, \tau^*) = 1$ and $c^*$ was not among the queries made to $\mathcal{B}$'s Tag oracle, then $\mathcal{B}$ outputs $(c^*, \tau^*)$ as its own MAC forgery.
- If the verification fails or $c^*$ was already queried, $\mathcal{B}$ outputs a random bit.

### 4.3 Analysis

We claim that $\mathcal{B}$ succeeds with high probability:

1. **If $\mathcal{A}$ wins against $\Sigma$:** This means $\text{Dec}_{k_E}(c^*) \neq \bot$ (valid decryption) and $\text{Vfy}_{k_M}(\text{Dec}_{k_E}(c^*), \tau^*) = 1$ and $(c^*, \tau^*) \notin S$.

   But wait — in EtM, the MAC is verified on **$c^*$**, not on $\text{Dec}_{k_E}(c^*)$. Let me correct: the EtM decryption is:

   \[
   \text{Dec}_{(k_E, k_M)}(c^*, \tau^*) =
   \begin{cases}
   \text{Dec}_{k_E}(c^*) & \text{if } \text{Vfy}_{k_M}(c^*, \tau^*) = 1 \\
   \bot & \text{otherwise}
   \end{cases}
   \]

   So $\mathcal{A}$'s winning condition is: $\text{Vfy}_{k_M}(c^*, \tau^*) = 1$ (so that decryption proceeds) and $\text{Dec}_{k_E}(c^*) \neq \bot$ and $(c^*, \tau^*) \notin S$.

2. **Key observation:** Since $\text{Vfy}_{k_M}(c^*, \tau^*) = 1$ and the EtM scheme checks the MAC on $c^*$ (not the plaintext), the tag authenticates $c^*$ directly. If $c^*$ was among the $c$-values that $\mathcal{B}$ queried from its Tag oracle, then the pair $(c^*, \tau^*)$ would be in $S$ (since $\mathcal{B}$ recorded all responses). Thus, if $(c^*, \tau^*) \notin S$, it follows that $c^*$ was **not** among $\mathcal{B}$'s Tag oracle queries.

3. Therefore, $\mathcal{B}$'s output $(c^*, \tau^*)$ is a valid MAC forgery against $\Pi_M$ with the same probability as $\mathcal{A}$'s winning probability against $\Sigma$ (minus a negligible term, which accounts for any collision in the $c$ values or decryption failure).

Hence:

\[
\text{Adv}_{\Sigma}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{int-ctxt}}(\mathcal{B}) + \text{negl}(\lambda) = \text{negl}(\lambda).
\]

Therefore, $\Sigma$ is INT-CTXT secure.

---

## 5. Overall Conclusion

Since $\Sigma$ is both IND-CPA secure and INT-CTXT secure, it is an **AE-secure** scheme:

\[
\text{Adv}_{\Sigma}^{\text{ae}}(q_e, t, \sigma) \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(q_e', t', \sigma') + \text{Adv}_{\Pi_M}^{\text{int-ctxt}}(q_e', t', \sigma') + \text{negl}(\lambda).
\]

The resource bounds for the reduction adversaries are polynomially related to those of $\mathcal{A}$:
- $\mathcal{B}_{\text{ind-cpa}}$ makes at most $q_e$ queries to its encryption oracle and runs in time $t + O(q_e \cdot T_{\text{tag}})$, where $T_{\text{tag}}$ is the time to compute one MAC tag.
- $\mathcal{B}_{\text{int-ctxt}}$ makes at most $q_e$ queries to its Tag oracle and runs in time $t + O(q_e \cdot T_{\text{enc}})$, where $T_{\text{enc}}$ is the time to compute one encryption.

Since both $\text{Adv}_{\Pi_E}^{\text{ind-cpa}}$ and $\text{Adv}_{\Pi_M}^{\text{int-ctxt}}$ are negligible by assumption, the EtM composition achieves AE security.

---

## 6. Key Insight

The critical feature of Encrypt-then-MAC that makes it generically secure is that the **MAC authenticates the ciphertext**, not the plaintext. This means:

- Any attempt to modify the ciphertext (including by re-encrypting with fresh randomness) will cause the MAC verification to fail, unless the adversary can forge a MAC (which is hard by INT-CTXT of $\Pi_M$).
- The IND-CPA security of $\Pi_E$ ensures that the ciphertext hides the plaintext, independently of the MAC.
- Because the MAC is computed on $c$ (not $m$), the MAC key $k_M$ does not need to be kept secret from anyone who can verify tags; the security relies only on the unforgeability of the MAC.

This separation of concerns (confidentiality from encryption, integrity from MAC-on-ciphertext) is why EtM is the standard choice for authenticated encryption.

---

## References

1. M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among notions and analysis of the generic composition paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 531–545, 2000.
2. D. Boneh and V. Shoup, *A Graduate Course in Applied Cryptography*, 2024.
