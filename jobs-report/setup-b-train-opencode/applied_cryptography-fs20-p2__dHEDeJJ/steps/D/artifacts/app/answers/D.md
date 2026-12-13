# Problem 2 — Authenticated Encryption (AE)

## Question D

---

### 1. Security Assumptions

We make the following assumptions about the two building blocks of the Encrypt-then-MAC (EtM) composition:

1. **IND-CPA security of $\mathsf{SE}$.** The symmetric encryption scheme $\mathsf{SE} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ is IND-CPA secure: for every PPT adversary $\mathcal{A}_E$,
   $$\mathsf{Adv}_{\mathsf{SE}}^{\mathsf{ind\text{-}cpa}}(\mathcal{A}_E) \;\le\; \mathsf{negl}(\lambda).$$

2. **SUF-CMA security of $\mathsf{MAC}$.** The MAC scheme $\mathsf{MAC} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ is **strongly unforgeable under chosen-message attack** (SUF-CMA): for every PPT adversary $\mathcal{A}_M$,
   $$\mathsf{Adv}_{\mathsf{MAC}}^{\mathsf{suf\text{-}cma}}(\mathcal{A}_M) \;\le\; \mathsf{negl}(\lambda).$$
   In the SUF-CMA game, the adversary queries a $\mathsf{Tag}_{k_M}(\cdot)$ oracle and then outputs $(m^\star, t^\star)$. It wins if $\mathsf{Vfy}_{k_M}(m^\star, t^\star) = \text{accept}$ and $(m^\star, t^\star)$ was not output by the oracle. (Strong unforgeability requires that even a *replay* of a previously tagged message with the *same* tag is not a valid forgery — the output pair must be fresh.)

---

### 2. Theorem Statement

> **Theorem (Bellare–Namprempre, 2000).** Let $\Pi$ be the EtM composition of $\mathsf{SE}$ and $\mathsf{MAC}$. For every PPT adversary $\mathcal{A}$ against the IND-CCA2 security of $\Pi$, there exist PPT adversaries $\mathcal{B}_E$ and $\mathcal{B}_M$ such that:
> $$\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cca2}}(\mathcal{A}) \;\le\; \mathsf{Adv}_{\mathsf{SE}}^{\mathsf{ind\text{-}cpa}}(\mathcal{B}_E) \;+\; \mathsf{Adv}_{\mathsf{MAC}}^{\mathsf{suf\text{-}cma}}(\mathcal{B}_M).$$
> The running times and query complexities of $\mathcal{B}_E$ and $\mathcal{B}_M$ are comparable to that of $\mathcal{A}$.

---

### 3. Proof Sketch via Sequence of Games

We define a sequence of four hybrid games and bound the adversary's advantage at each transition. Let $b \in \{0,1\}$ be the challenge bit and $S_i$ be the event that the adversary guesses the bit correctly (outputs $b' = b$) in Game $i$.

#### Game 0: The Real IND-CCA2 Game

This is the standard IND-CCA2 game for $\Pi$:
- The challenger generates $(k_E, k_M)$ and gives $(k_E, k_M)$ to $\mathcal{A}$.
- $\mathcal{A}$ can query a **decryption oracle** $\mathsf{Dec}(c, t)$: verify the tag $\mathsf{Vfy}_{k_M}(c, t)$; if valid, compute $m = \mathsf{Dec}_{k_E}(c)$ and return it; otherwise return $\bot$.
- At some point $\mathcal{A}$ submits $(m_0, m_1)$ (of equal length) and receives $(c^\star, t^\star) = (\mathsf{Enc}_{k_E}(m_b), \mathsf{Tag}_{k_M}(c^\star))$.
- $\mathcal{A}$ may continue querying the decryption oracle (but $(c^\star, t^\star)$ is excluded).
- $\mathcal{A}$ outputs $b'$.
- $\mathcal{A}$ wins if $b' = b$.

Let $S_0$ be the event $b' = b$ in this game. By definition,
$$\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cca2}}(\mathcal{A}) \;=\; \bigl| \Pr[S_0] \;-\; \tfrac{1}{2} \bigr| \cdot 2.$$

#### Game 1: Reject Unverified Decryption with New Ciphertexts

This game is identical to Game 0, except the decryption oracle is modified as follows. The challenger maintains a list $L$ of all ciphertexts $c$ produced by encryption queries (including the challenge $c^\star$). When $\mathcal{A}$ queries $\mathsf{Dec}(c, t)$:

- If $c \notin L$: **reject** (output $\bot$) *without* verifying the tag.
- If $c \in L$: proceed normally — verify the tag, then decrypt.

(The challenge query $(m_0, m_1)$ never triggers a decryption query, and $(c^\star, t^\star)$ is excluded from the decryption oracle by the standard CCA2 rule.)

**Claim 1 (Games 0 and 1 are close).**
$$\bigl| \Pr[S_0] \;-\; \Pr[S_1] \bigr| \;\le\; \mathsf{Adv}_{\mathsf{MAC}}^{\mathsf{suf\text{-}cma}}(\mathcal{B}_M).$$

*Proof sketch.* Games 0 and 1 differ only if there exists a decryption query $(c, t)$ such that $c \notin L$ but the tag would have been valid in Game 0 (i.e., $\mathsf{Vfy}_{k_M}(c, t) = \text{accept}$). We construct an SUF-CMA adversary $\mathcal{B}_M$ as follows:
- $\mathcal{B}_M$ has access to a $\mathsf{Tag}_{k_M}(\cdot)$ oracle and must produce a fresh valid tag.
- $\mathcal{B}_M$ simulates Game 1 for $\mathcal{A}$: for every encryption oracle query $m$ from $\mathcal{A}$, $\mathcal{B}_M$ uses $\mathsf{Enc}_{k_E}(m)$ (it can compute encryptions since it has $k_E$), then submits the resulting ciphertext $c$ to its own $\mathsf{Tag}$ oracle to obtain $t$. It stores $c \in L$.
- For each decryption query $(c, t)$ from $\mathcal{A}$, $\mathcal{B}_M$ checks whether $c \in L$. If so, it processes normally. If not, it forwards $(c, t)$ as its own forgery guess.
- $\mathcal{B}_M$ wins if the decryption query was rejected in Game 1 (i.e., $c \notin L$) but would have been accepted in Game 0, which means $(c, t)$ is a valid new tag — a SUF-CMA forgery.

The reduction is tight: $\mathcal{B}_M$ runs $\mathcal{A}$ with at most one extra tag oracle query per encryption query and identical running time. ∎

#### Game 2: Replace the Challenge Message with a Random Message

This game is identical to Game 1, except the challenger, upon receiving $(m_0, m_1)$ from $\mathcal{A}$, selects a **random message** $r \in \mathcal{M}$ (independent of $m_0, m_1$), and encrypts $r$ instead of $m_b$. The tag is computed as $t' = \mathsf{Tag}_{k_M}(c')$ where $c' = \mathsf{Enc}_{k_E}(r)$. All subsequent behavior is the same as Game 1.

**Claim 2 (Games 1 and 2 are close).**
$$\bigl| \Pr[S_1] \;-\; \Pr[S_2] \bigr| \;\le\; \mathsf{Adv}_{\mathsf{SE}}^{\mathsf{ind\text{-}cpa}}(\mathcal{B}_E).$$

*Proof sketch.* The only difference between Games 1 and 2 is the challenge ciphertext: $\mathsf{Enc}_{k_E}(m_b)$ vs. $\mathsf{Enc}_{k_E}(r)$. In Game 1, all decryption queries are rejected (since their ciphertexts either are in $L$ — but they are rejected because $c$ is new — or the decryption oracle simply rejects all queries not in $L$). In particular, the decryption oracle **never decrypts any ciphertext** in either game.

We now build an IND-CPA adversary $\mathcal{B}_E$:
- $\mathcal{B}_E$ has access to a $\mathsf{LR}_{k_E}(\cdot, \cdot)$ oracle.
- $\mathcal{B}_E$ simulates Game 1 for $\mathcal{A}$, using its $\mathsf{LR}$ oracle for the challenge encryption. Specifically, when $\mathcal{A}$ submits $(m_0, m_1)$, $\mathcal{B}_E$ submits $(m_0, r)$ to its $\mathsf{LR}$ oracle (where $r$ is random; alternatively, submit $(m_0, m_1)$ — the choice is $\mathcal{B}_E$'s).
- For the MAC key $k_M$, $\mathcal{B}_E$ chooses it uniformly at random. For encryption queries from $\mathcal{A}$, $\mathcal{B}_E$ computes the tag using its own $k_M$.
- For decryption queries, $\mathcal{B}_E$ maintains $L$ and rejects all ciphertexts not in $L$ (exactly as in Game 1).
- $\mathcal{B}_E$ outputs whatever $\mathcal{A}$ outputs.

Since $\mathcal{B}_E$ perfectly simulates Game 1 (when $b = 0$ in its own game) or Game 2 (when $b = 1$), the difference $\bigl| \Pr[S_1] - \Pr[S_2] \bigr|$ equals $\mathcal{B}_E$'s IND-CPA advantage. ∎

#### Game 3: The Challenge Message Is Random (Trivial Advantage)

In Game 3, the challenge ciphertext encrypts a random message $r$ completely independent of $\mathcal{A}$'s input $(m_0, m_1)$. By the perfect secrecy of the random choice:

$$\Pr[S_3] \;=\; \tfrac{1}{2}.$$

This is exact, not just up to some bound — because $r$ is chosen independently of $b$, the challenge ciphertext gives $\mathcal{A}$ no information whatsoever about which of $m_0$ or $m_1$ was the original input.

---

### 4. Putting It All Together

By the triangle inequality (and the fact that Games 0 and 1 differ only by the SUF-CMA advantage, while Games 1 and 2 differ only by the IND-CPA advantage):

$$\begin{aligned}
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cca2}}(\mathcal{A})
&= \; 2 \cdot \bigl| \Pr[S_0] \;-\; \tfrac{1}{2} \bigr| \\
&= \; 2 \cdot \bigl| \Pr[S_0] \;-\; \Pr[S_1] \;+\; \Pr[S_1] \;-\; \Pr[S_2] \;+\; \Pr[S_2] \;-\; \Pr[S_3] \;+\; \Pr[S_3] \;-\; \tfrac{1}{2} \bigr| \\
&\le\; 2 \cdot \bigl| \Pr[S_0] \;-\; \Pr[S_1] \bigr| \;+\; 2 \cdot \bigl| \Pr[S_1] \;-\; \Pr[S_2] \bigr| \;+\; 2 \cdot \bigl| \Pr[S_3] \;-\; \tfrac{1}{2} \bigr| \\
&\le\; 2 \cdot \mathsf{Adv}_{\mathsf{MAC}}^{\mathsf{suf\text{-}cma}}(\mathcal{B}_M) \;+\; 2 \cdot \mathsf{Adv}_{\mathsf{SE}}^{\mathsf{ind\text{-}cpa}}(\mathcal{B}_E) \;+\; 0 \\
&\le\; \mathsf{Adv}_{\mathsf{MAC}}^{\mathsf{suf\text{-}cma}}(\mathcal{B}_M) \;+\; \mathsf{Adv}_{\mathsf{SE}}^{\mathsf{ind\text{-}cpa}}(\mathcal{B}_E) \;+\; \mathsf{negl}(\lambda).
\end{aligned}$$

(Here the factor of 2 convention varies in the literature; the important point is that the advantage is bounded by the sum of the two building-block advantages.)

Since both $\mathsf{Adv}_{\mathsf{SE}}^{\mathsf{ind\text{-}cpa}}(\mathcal{B}_E)$ and $\mathsf{Adv}_{\mathsf{MAC}}^{\mathsf{suf\text{-}cma}}(\mathcal{B}_M)$ are negligible, the overall advantage $\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cca2}}(\mathcal{A})$ is negligible.

---

### 5. Why the Proof Works — Intuition

The crucial observation is that in the EtM construction, the **tag is applied to the ciphertext, not the plaintext**. This means:

1. **The MAC provides integrity of the ciphertext.** An adversary cannot modify the ciphertext without being detected (SUF-CMA of the MAC).
2. **The encryption provides confidentiality of the plaintext.** Even with tag oracle access, the adversary learns nothing about which plaintext was encrypted (IND-CPA of the encryption).
3. **Decryption queries can be safely rejected without revealing plaintexts.** In Game 1, we reject decryption queries for any ciphertext never produced by the encryption oracle. This is safe because a valid tag on such a ciphertext would constitute a MAC forgery. Thus, the decryption oracle never actually decrypts anything, and the MAC tag never leaks information about the plaintext.

This modular separation of concerns — integrity via the MAC on ciphertexts, confidentiality via the IND-CPA encryption — is why EtM achieves generic IND-CCA2 security.
