# Problem 2, Question D: Generic Security Proof for Encrypt-then-MAC (EtM)

## 1. Security Assumptions

We prove that the EtM construction is generically secure under the following assumptions:

1. **The symmetric encryption scheme** $\Pi_E = (\textsf{KGen}_E, \textsf{Enc}, \textsf{Dec})$ is **IND-CPA secure**.
2. **The MAC scheme** $\Pi_M = (\textsf{KGen}_M, \textsf{Tag}, \textsf{Vfy})$ is **UF-CMA (INT-CTXT) secure**.

No additional assumptions (such as the MAC being a pseudorandom function) are needed. This is the key advantage of EtM over E&M.

---

## 2. The EtM Construction

Recall from Question B, the EtM construction $\Pi_{\textsf{EtM}} = (\textsf{KGen}, \textsf{Encrypt}, \textsf{Decrypt})$ is defined by:

$$
\begin{aligned}
\textsf{KGen}(1^\lambda) &\to (K_E, K_M), &&\text{where } K_E \gets \textsf{KGen}_E(1^\lambda),\ K_M \gets \textsf{KGen}_M(1^\lambda); \\
\textsf{Encrypt}_{(K_E, K_M)}(m) &= (c, t), &&\text{where } c = \textsf{Enc}_{K_E}(m),\ t = \textsf{Tag}_{K_M}(c); \\
\textsf{Decrypt}_{(K_E, K_M)}(c, t) &=
\begin{cases}
\textsf{Dec}_{K_E}(c) & \text{if } \textsf{Vfy}_{K_M}(c, t) = 1, \\
\bot & \text{otherwise}.
\end{cases}
\end{aligned}
$$

---

## 3. Theorem Statement

**Theorem.** If $\Pi_E$ is IND-CPA secure and $\Pi_M$ is UF-CMA secure, then the EtM construction $\Pi_{\textsf{EtM}}$ is IND-CCA2 secure (i.e., AE-secure). Formally, for any PPT adversary $\mathcal{A}$ against the IND-CCA2 security of $\Pi_{\textsf{EtM}}$, there exist PPT adversaries $\mathcal{B}_E$ and $\mathcal{B}_M$ such that:

$$
\text{Adv}^{\text{ind-cca}}_{\Pi_{\textsf{EtM}}}(\mathcal{A}) \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_E) + \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M).
$$

---

## 4. Proof Sketch (Game-Hopping Argument)

We define a sequence of games and bound the distinguishing advantage between consecutive games. Let $\text{Win}_i$ denote the event that $\mathcal{A}$ wins (outputs $b' = b$) in game $G_i$.

### Game $G_0$: The Real IND-CCA Game

This is the standard IND-CCA game for $\Pi_{\textsf{EtM}}$:

1. **Setup.** The challenger generates $(K_E, K_M) \gets \textsf{KGen}(1^\lambda)$.
2. **Query Phase.** The adversary $\mathcal{A}$ may query:
   - **Encryption oracle:** on input $m$, return $(\textsf{Enc}_{K_E}(m), \textsf{Tag}_{K_M}(\textsf{Enc}_{K_E}(m)))$.
   - **Decryption oracle:** on input $(c, t)$, return $\textsf{Dec}_{K_E}(c)$ if $\textsf{Vfy}_{K_M}(c, t) = 1$, else return $\bot$. (The challenge ciphertext itself cannot be queried.)
3. **Challenge.** $\mathcal{A}$ submits $(m_0, m_1)$. The challenger picks $b \xleftarrow{\$} \{0,1\}$ and returns the challenge $(c^*, t^*) = (\textsf{Enc}_{K_E}(m_b), \textsf{Tag}_{K_M}(\textsf{Enc}_{K_E}(m_b)))$.
4. **Guess Phase.** $\mathcal{A}$ may continue querying the oracles (except the challenge ciphertext). Finally, $\mathcal{A}$ outputs $b'$.
5. **Win:** $\mathcal{A}$ wins if $b' = b$.

So $\Pr[\text{Win}_0] = \Pr[b' = b]$ in the real IND-CCA game.

### Game $G_1$: Replace the Challenge Message with a Dummy

Same as $G_0$, but the challenge ciphertext encrypts a fixed dummy message $m^* = 0^{|m_0|}$ instead of the challenger's chosen $m_b$:

- Challenge: $(c^*, t^*) = (\textsf{Enc}_{K_E}(m^*), \textsf{Tag}_{K_M}(\textsf{Enc}_{K_E}(m^*)))$.

#### Transition $G_0 \to G_1$: Bounded by IND-CPA security of $\Pi_E$

We construct an adversary $\mathcal{B}_E$ against the IND-CPA security of $\Pi_E$:

- $\mathcal{B}_E$ generates $K_M \gets \textsf{KGen}_M(1^\lambda)$ on its own.
- $\mathcal{B}_E$ simulates the EtM environment for $\mathcal{A}$:
  - **Encryption oracle:** on input $m$, query the IND-CPA encryption oracle on $m$ to get $c = \textsf{Enc}_{K_E}(m)$, then compute $t = \textsf{Tag}_{K_M}(c)$, and return $(c, t)$ to $\mathcal{A}$.
  - **Challenge:** receive $(m_0, m_1)$ from $\mathcal{A}$, forward $(m_0, m_1)$ to the IND-CPA challenger as the challenge pair. Receive $c^*$ from the challenger (which encrypts either $m_0$ or $m_1$). Compute $t^* = \textsf{Tag}_{K_M}(c^*)$ and return $(c^*, t^*)$ to $\mathcal{A}$.
  - **Decryption oracle:** on input $(c, t)$, check $\textsf{Vfy}_{K_M}(c, t)$. If $1$, compute and return $\textsf{Dec}_{K_E}(c)$ using $\mathcal{B}_E$'s own $K_E$; else return $\bot$.
- $\mathcal{B}_E$ outputs whatever $\mathcal{A}$ outputs as its guess $b'$.

This simulation is **perfect**: $\mathcal{B}_E$ has both $K_E$ and $K_M$, so it can perfectly simulate the EtM oracles. The only difference between $G_0$ and $G_1$ is whether the challenge ciphertext encrypts $m_b$ (chosen by the real game) or $m^*$ (chosen by $\mathcal{B}_E$ as one side of the IND-CPA challenge). Since $\mathcal{B}_E$ embeds the IND-CPA challenge directly:

$$
\Bigl| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] \Bigr| \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_E).
$$

### Game $G_2$: Abort on Successful MAC Forgery

Same as $G_1$, but we define a flag "Forge" that is set to $1$ if at any point during the decryption oracle queries, the adversary submits a ciphertext $(c, t)$ such that:

- $\textsf{Vfy}_{K_M}(c, t) = 1$ (the tag is valid), **and**
- $c \notin S$, where $S$ is the set of all ciphertexts returned to $\mathcal{A}$ by the encryption oracle and the challenge oracle.

If "Forge" is set, we say the game has an **abortion event**. Let $P_{\text{Forge}} = \Pr[\text{"Forge" is set in } G_1]$.

#### Transition $G_1 \to G_2$: Bounded by UF-CMA security of $\Pi_M$

We construct an adversary $\mathcal{B}_M$ against the UF-CMA security of $\Pi_M$:

- $\mathcal{B}_M$ generates $K_E \gets \textsf{KGen}_E(1^\lambda)$ on its own.
- $\mathcal{B}_M$ simulates the EtM environment for $\mathcal{A}$:
  - **Encryption oracle:** on input $m$, compute $c = \textsf{Enc}_{K_E}(m)$, $t = \textsf{Tag}_{K_M}(c)$, add $c$ to a set $S$, and return $(c, t)$ to $\mathcal{A}$.
  - **Challenge:** receive $(m_0, m_1)$ from $\mathcal{A}$, pick $b \xleftarrow{\$} \{0,1\}$, compute $c = \textsf{Enc}_{K_E}(m_b)$, $t = \textsf{Tag}_{K_M}(c)$, add $c$ to $S$, and return $(c, t)$.
  - **Decryption oracle:** on input $(c, t)$, check $\textsf{Vfy}_{K_M}(c, t)$. If $1$, return $\textsf{Dec}_{K_E}(c)$; else return $\bot$.
- After $\mathcal{A}$ finishes, if "Forge" was triggered, $\mathcal{B}_M$ knows the valid pair $(c^*, t^*)$ where $c^* \notin S$, and outputs this as its UF-CMA forgery. If no forgery occurred, $\mathcal{B}_M$ outputs a random pair (which will be rejected, but that is acceptable — we only bound the forgery probability).

This simulation is perfect: $\mathcal{B}_M$ has both keys and can perfectly simulate the EtM oracles. The event "Forge" in $G_1$ corresponds exactly to $\mathcal{B}_M$ winning the UF-CMA game:

$$
P_{\text{Forge}} = \Pr[\text{"Forge" in } G_1] \leq \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M).
$$

### Game $G_3$: After the Abortion Event

Same as $G_2$, but we reason about what happens when "Forge" is set. In this game:

- The challenge is still $(c^*, t^*) = (\textsf{Enc}_{K_E}(m^*), \textsf{Tag}_{K_M}(\textsf{Enc}_{K_E}(m^*)))$, where $m^*$ is the fixed dummy.
- If the adversary ever forges a valid MAC tag for a fresh ciphertext, the game already flagged this.
- **Crucially**, if no forgery occurs, the adversary has **no valid ciphertext for any message other than $m^*$** — all its decryption oracle queries either returned $\bot$ (bad tag) or decrypted to a previously-queried message (which is allowed but doesn't help distinguish $m_0$ from $m_1$).

Since the challenge ciphertext encrypts the fixed $m^*$ regardless of whether $b = 0$ or $b = 1$, and the adversary cannot produce any valid ciphertext for $m_0$ or $m_1$ (without forging), the adversary's view is **identical** in both cases:

$$
\Pr[\text{Win}_3 \mid \neg\text{"Forge"}] = \tfrac{1}{2}.
$$

The abortion event itself can only happen with probability at most $P_{\text{Forge}}$, so:

$$
\Bigl| \Pr[\text{Win}_2] - \tfrac{1}{2} \Bigr| \leq P_{\text{Forge}} \leq \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M).
$$

### Final Bound (Triangle Inequality)

By the triangle inequality:

$$
\begin{aligned}
\text{Adv}^{\text{ind-cca}}_{\Pi_{\textsf{EtM}}}(\mathcal{A}) &= \Bigl| \Pr[\text{Win}_0] - \tfrac{1}{2} \Bigr| \\
&= \Bigl| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] + \Pr[\text{Win}_1] - \Pr[\text{Win}_2] + \Pr[\text{Win}_2] - \tfrac{1}{2} \Bigr| \\
&\leq \Bigl| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] \Bigr| + \Bigl| \Pr[\text{Win}_1] - \Pr[\text{Win}_2] \Bigr| + \Bigl| \Pr[\text{Win}_2] - \tfrac{1}{2} \Bigr| \\
&\leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_E) + \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M) + \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M) \\
&\leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_E) + 2 \cdot \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M).
\end{aligned}
$$

Since both $\text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_E)$ and $\text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M)$ are negligible (by our security assumptions), $\text{Adv}^{\text{ind-cca}}_{\Pi_{\textsf{EtM}}}(\mathcal{A})$ is negligible. Therefore, $\Pi_{\textsf{EtM}}$ is IND-CCA2 secure.

---

## 5. Why the MAC Does Not Need to Be a PRF

A critical point: this proof only requires UF-CMA security of the MAC, **not** PRF security. This is because the MAC covers the **ciphertext** $c$, not the plaintext $m$.

- The ciphertext $c = \textsf{Enc}_{K_E}(m)$ hides the plaintext (by IND-CPA of $\Pi_E$).
- The MAC tag $t = \textsf{Tag}_{K_M}(c)$ is a function of $c$, not $m$. Even if $\textsf{Tag}$ leaks information about its input, it only leaks information about the ciphertext $c$, which is already protected by IND-CPA.
- Therefore, a UF-CMA MAC is sufficient — we do not need the MAC to be a PRF, unlike E&M where the tag covers $m$ directly.

---

## 6. Summary

| Element | Detail |
|---|---|
| **Assumptions** | $\Pi_E$ is IND-CPA; $\Pi_M$ is UF-CMA |
| **Method** | Game-hopping reduction (4 games) |
| **Hop $G_0 \to G_1$** | Bounded by IND-CPA of $\Pi_E$ (challenge message replaced with dummy) |
| **Hop $G_1 \to G_2$** | Bounded by UF-CMA of $\Pi_M$ (abort on MAC forgery of fresh ciphertext) |
| **Hop $G_2 \to \text{random}$** | After forgery event, challenge is independent of $b$, so $\Pr[\text{Win}] = 1/2$ |
| **Key insight** | MAC covers ciphertext (not plaintext), so MAC does not need PRF security |
| **Result** | $\text{Adv}^{\text{ind-cca}}_{\Pi_{\textsf{EtM}}}(\mathcal{A}) \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_E) + 2 \cdot \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M)$ |

This establishes that EtM is **generically secure**: the proof works for *any* IND-CPA encryption scheme and *any* UF-CMA MAC scheme, without requiring any additional properties.
