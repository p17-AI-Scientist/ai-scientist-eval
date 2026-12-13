# Problem 2D: Sketch Proof That EtM Is Generically Secure

## 1. Setup and Security Assumptions

Let the symmetric encryption scheme be $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}_E, \mathsf{Dec}_E)$ and the MAC scheme be $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}_M, \mathsf{Vfy}_M)$.

The **EtM (Encrypt-then-MAC)** composition $\Pi_{\mathsf{EtM}} = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ is defined as follows:

- **Key generation:** $\mathsf{KGen}(1^\lambda)$:
  1. $k_e \leftarrow \mathsf{KGen}_E(1^\lambda)$.
  2. $k_m \leftarrow \mathsf{KGen}_M(1^\lambda)$.
  3. Output $k = (k_e, k_m)$.

- **Encryption:** $\mathsf{Enc}_{(k_e, k_m)}(m)$:
  1. $c \leftarrow \mathsf{Enc}_E^{k_e}(m)$.
  2. $t \leftarrow \mathsf{Tag}_M^{k_m}(c)$.
  3. Output $(c, t)$.

- **Decryption:** $\mathsf{Dec}_{(k_e, k_m)}(c, t)$:
  1. If $\mathsf{Vfy}_M^{k_m}(c, t) \neq \top$, return $\bot$.
  2. $m \leftarrow \mathsf{Dec}_E^{k_e}(c)$.
  3. Return $m$.

### Security Assumptions

We make **two** assumptions about the component schemes:

1. **(A1)** $\Pi_E$ is **IND-CPA secure**: For every PPT adversary $\mathcal{A}_E$, the advantage $\mathbf{Adv}_{\Pi_E}^{\mathsf{ind-cpa}}(\mathcal{A}_E)$ is negligible in $\lambda$.
2. **(A2)** $\Pi_M$ is **EUF-CMA secure** (existentially unforgeable under chosen-message attacks): For every PPT adversary $\mathcal{A}_M$, the advantage $\mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{A}_M)$ is negligible in $\lambda$.

### Claim

> **Theorem.** Under assumptions (A1) and (A2), the EtM composition $\Pi_{\mathsf{EtM}}$ is IND-CCA secure. Since IND-CCA security implies both IND-CPA and INT-CTXT security, $\Pi_{\mathsf{EtM}}$ is AE secure.

---

## 2. Security Game

We work with the **IND-CCA game** for $\Pi_{\mathsf{EtM}}$. An adversary $\mathcal{A}$ interacts with a challenger as follows:

1. The challenger generates $k = (k_e, k_m) \leftarrow \mathsf{KGen}(1^\lambda)$.
2. $\mathcal{A}$ is given access to:
   - **Encryption oracle** $\mathcal{O}_{\mathsf{enc}}(m)$: returns $\mathsf{Enc}_k(m)$.
   - **Decryption oracle** $\mathcal{O}_{\mathsf{dec}}(c, t)$: returns $\mathsf{Dec}_k(c, t)$.
3. $\mathcal{A}$ outputs a challenge pair $(m_0, m_1)$ with $|m_0| = |m_1|$.
4. The challenger picks $b \leftarrow \{0, 1\}$ uniformly and computes $(c^*, t^*) \leftarrow \mathsf{Enc}_k(m_b)$.
5. $\mathcal{A}$ continues to query oracles, **except it may not query** $(c^*, t^*)$ to $\mathcal{O}_{\mathsf{dec}}$.
6. $\mathcal{A}$ outputs a guess $b'$.
7. $\mathcal{A}$ wins if $b' = b$.

The advantage of $\mathcal{A}$ is $\mathbf{Adv}_{\Pi_{\mathsf{EtM}}}^{\mathsf{ind-cca}}(\mathcal{A}) = \left|\Pr[b' = b] - \frac{1}{2}\right|$.

---

## 3. Game-Hopping Proof

We prove the theorem by defining a sequence of games $\mathsf{Game}_0, \mathsf{Game}_1, \mathsf{Game}_2, \mathsf{Game}_3$ and bounding the advantage difference between consecutive games.

### Game 0: The Real Game

This is the real IND-CCA game as defined above. $\mathcal{A}$'s advantage in Game 0 is exactly $\mathbf{Adv}_{\Pi_{\mathsf{EtM}}}^{\mathsf{ind-cca}}(\mathcal{A})$.

### Game 1: Reject MAC Forgeries in the Decryption Oracle

Modify the decryption oracle $\mathcal{O}_{\mathsf{dec}}$: the challenger maintains a list $\mathcal{L} \subseteq \{0,1\}^*$ of all ciphertexts $c$ returned by $\mathcal{O}_{\mathsf{enc}}$. When queried with $(c, t)$:

- If $\mathsf{Vfy}_M^{k_m}(c, t) \neq \top$, return $\bot$.
- If $\mathsf{Vfy}_M^{k_m}(c, t) = \top$ and $c \notin \mathcal{L}$ (and $(c, t) \neq (c^*, t^*)$), return $\bot$.
- If $\mathsf{Vfy}_M^{k_m}(c, t) = \top$ and $c \in \mathcal{L}$, return $\mathsf{Dec}_E^{k_e}(c)$.

In other words, in Game 1, the decryption oracle rejects any ciphertext whose MAC tag is valid but whose ciphertext $c$ was never produced by the encryption oracle (i.e., it rejects forgeries).

**Claim:** $\left|\Pr[\mathcal{A} \text{ wins Game 0}] - \Pr[\mathcal{A} \text{ wins Game 1}]\right| \leq \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{B}_1)$ for some PPT adversary $\mathcal{B}_1$ constructed from $\mathcal{A}$.

*Proof sketch.* Suppose $\mathcal{A}$ distinguishes Game 0 from Game 1. This can only happen if $\mathcal{A}$ produces a ciphertext $(c', t')$ such that $\mathsf{Vfy}_M^{k_m}(c', t') = \top$, $c' \notin \mathcal{L}$, and $(c', t') \neq (c^*, t^*)$ (i.e., $\mathcal{A}$ forges a valid MAC on a "new" ciphertext $c'$). We construct $\mathcal{B}_1$ that breaks the EUF-CMA security of $\Pi_M$:

1. $\mathcal{B}_1$ receives a MAC verification key and has oracle access to $\mathsf{Tag}_M^{k_m}(\cdot)$.
2. $\mathcal{B}_1$ generates $k_e \leftarrow \mathsf{KGen}_E(1^\lambda)$.
3. $\mathcal{B}_1$ simulates the EtM IND-CCA game for $\mathcal{A}$:
   - For each encryption query $m$ from $\mathcal{A}$: compute $c = \mathsf{Enc}_E^{k_e}(m)$ and $t = \mathsf{Tag}_M^{k_m}(c)$ using the MAC oracle; return $(c, t)$. Record $c$ in $\mathcal{L}$.
   - For each decryption query $(c, t)$ from $\mathcal{A}$: compute $(c', t')$ by encrypting a random message to get $c' = \mathsf{Enc}_E^{k_e}(\bot)$ and tagging with the oracle; return $\mathsf{Dec}_E^{k_e}(c)$ (simulated; the decryption is just for $\mathcal{A}$'s benefit, but we only need the simulation to be correct for ciphertexts in $\mathcal{L}$).
   - When $\mathcal{A}$ outputs the challenge $(m_0, m_1)$: pick a random $b$, compute $c^* = \mathsf{Enc}_E^{k_e}(m_b)$ and $t^* = \mathsf{Tag}_M^{k_m}(c^*)$ using the MAC oracle; return $(c^*, t^*)$.
   - For subsequent decryption queries, simulate as before (reject forgeries in $\mathcal{L}$).
4. When $\mathcal{A}$ outputs $(c', t')$ that satisfies $\mathsf{Vfy}_M^{k_m}(c', t') = \top$, $c' \notin \mathcal{L}$, output $(c', t')$ as a forgery.

The simulation is perfect because $\mathcal{B}_1$ has access to the real MAC oracle for every $c$ it needs to tag. The reduction is tight: $\mathcal{B}_1$ succeeds whenever $\mathcal{A}$ forges a MAC tag for an unqueried ciphertext. ∎

Since $\Pi_M$ is EUF-CMA secure, the difference between Game 0 and Game 1 is **negligible**.

### Game 2: Replace the Challenge Encryption with Random

In Game 2, the challenge encryption is modified: instead of $c^* = \mathsf{Enc}_E^{k_e}(m_b)$, we set $c^* = \mathsf{Enc}_E^{k_e}(r)$, where $r$ is a random message of the same length as $m_0$ and $m_1$ (and $r \notin \{m_0, m_1\}$). The tag $t^* = \mathsf{Tag}_M^{k_m}(c^*)$ is still computed normally.

**Claim:** $\left|\Pr[\mathcal{A} \text{ wins Game 1}] - \Pr[\mathcal{A} \text{ wins Game 2}]\right| \leq \mathbf{Adv}_{\Pi_E}^{\mathsf{ind-cpa}}(\mathcal{B}_2)$ for some PPT adversary $\mathcal{B}_2$ constructed from $\mathcal{A}$.

*Proof sketch.* We construct $\mathcal{B}_2$ that distinguishes the IND-CPA encryption of $m_0$ vs. $r$ (or $m_1$ vs. $r$):

1. $\mathcal{B}_2$ receives the encryption key $k_e$ from the IND-CPA challenger.
2. $\mathcal{B}_2$ generates $k_m \leftarrow \mathsf{KGen}_M(1^\lambda)$ and simulates the game for $\mathcal{A}$.
3. For encryption queries from $\mathcal{A}$: $\mathcal{B}_2$ computes $c = \mathsf{Enc}_E^{k_e}(m)$ and tags using a self-contained MAC (with $k_m$).
4. For decryption queries: $\mathcal{B}_2$ uses $\mathsf{Dec}_E^{k_e}$ directly and the self-contained MAC for verification.
5. When $\mathcal{A}$ outputs $(m_0, m_1)$, $\mathcal{B}_2$ forwards $m_0$ and $r$ to its IND-CPA challenger (choosing $r$ itself).
6. The challenger returns a ciphertext $c^*$, which $\mathcal{B}_2$ tags with $t^* = \mathsf{Tag}_M^{k_m}(c^*)$ and forwards to $\mathcal{A}$.
7. $\mathcal{B}_2$ returns $\mathcal{A}$'s guess as its own.

The simulation is perfect in both cases: if the challenger encrypts $m_0$, this is Game 1; if the challenger encrypts $r$, this is Game 2. Thus the advantage of distinguishing Games 1 and 2 is bounded by the IND-CPA advantage of $\Pi_E$. ∎

Since $\Pi_E$ is IND-CPA secure, the difference between Game 1 and Game 2 is **negligible**.

### Game 3: Replace the Challenge Tag with a Random Tag

In Game 3, the challenge tag is replaced: $t^*$ is chosen uniformly at random from the tag space $\{0,1\}^{|t|}$, independently of $c^*$.

**Claim:** $\left|\Pr[\mathcal{A} \text{ wins Game 2}] - \Pr[\mathcal{A} \text{ wins Game 3}]\right| \leq \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{B}_3)$ for some PPT adversary $\mathcal{B}_3$.

*Proof sketch.* We construct $\mathcal{B}_3$ that distinguishes the real MAC output from a random string for a fresh ciphertext $c^*$:

1. $\mathcal{B}_3$ has access to the MAC oracle and receives $k_m$.
2. $\mathcal{B}_3$ generates $k_e \leftarrow \mathsf{KGen}_E(1^\lambda)$, picks a random challenge message $r$, and encrypts $c^* = \mathsf{Enc}_E^{k_e}(r)$.
3. $\mathcal{B}_3$ queries the MAC oracle on $c^*$ to obtain $t_{\mathsf{real}}$, then queries the MAC oracle on a **different** random $c'$ to obtain $t'$.
4. $\mathcal{B}_3$ receives $c^*$ and $t$ from its own challenger (where $t$ is either $t_{\mathsf{real}}$ or a random string). It tags $t$ and sends $(c^*, t)$ to $\mathcal{A}$.
5. $\mathcal{A}$'s output determines $\mathcal{B}_3$'s guess.

Since $c^*$ was never queried to the MAC oracle (it was generated independently via encryption), the tag for $c^*$ is indistinguishable from random by the EUF-CMA security of $\Pi_M$. ∎

This difference is also **negligible**.

### Game 4: The Final Game

In Game 3 (and hence in Game 4), the challenge ciphertext $(c^*, t^*)$ consists of:
- $c^* = \mathsf{Enc}_E^{k_e}(r)$, where $r$ is a random message (independent of $m_0$ and $m_1$).
- $t^*$, a uniformly random string (independent of $c^*$).

The decryption oracle, by Game 1's modification, rejects all forgeries (ciphertexts not in $\mathcal{L}$). The only ciphertext in $\mathcal{L}$ that could reveal information about $b$ would be $c^*$ itself, but $(c^*, t^*)$ is not allowed to be queried to the decryption oracle. All other decryption queries reveal information about encryptions of messages **other than** the challenge messages.

Since $c^*$ is an encryption of a random message $r$ (not $m_0$ or $m_1$), and $t^*$ is random, the entire challenge $(c^*, t^*)$ is independent of $b$. The adversary's best guess is random:

$$\Pr[\mathcal{A} \text{ wins Game 4}] = \frac{1}{2}.$$

---

## 4. Putting It All Together

By the triangle inequality over the sequence of games:

$$\mathbf{Adv}_{\Pi_{\mathsf{EtM}}}^{\mathsf{ind-cca}}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins Game 0}] - \frac{1}{2}$$

$$\leq \left(\Pr[\mathcal{A} \text{ wins Game 0}] - \Pr[\mathcal{A} \text{ wins Game 1}]\right) + \left(\Pr[\mathcal{A} \text{ wins Game 1}] - \Pr[\mathcal{A} \text{ wins Game 2}]\right) + \left(\Pr[\mathcal{A} \text{ wins Game 2}] - \Pr[\mathcal{A} \text{ wins Game 3}]\right) + \left(\Pr[\mathcal{A} \text{ wins Game 3}] - \frac{1}{2}\right)$$

$$\leq \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{B}_1) + \mathbf{Adv}_{\Pi_E}^{\mathsf{ind-cpa}}(\mathcal{B}_2) + \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{B}_3) + 0.$$

Since $\Pi_E$ is IND-CPA secure and $\Pi_M$ is EUF-CMA secure, all three terms on the right-hand side are negligible functions of $\lambda$. Therefore, $\mathbf{Adv}_{\Pi_{\mathsf{EtM}}}^{\mathsf{ind-cca}}(\mathcal{A})$ is negligible for every PPT adversary $\mathcal{A}$.

∎

---

## 5. Why EtM Works (Intuition)

The key insight is that the **MAC tag protects the ciphertext**, not the plaintext. Because:

1. The tag is verified **before** decryption, any tampered ciphertext is rejected without any decryption attempt.
2. The encryption oracle is the **only** source of valid $(c, t)$ pairs, and the EUF-CMA security of the MAC guarantees that no other valid pair can be forged.
3. After rejecting forgeries, the only ciphertext that can possibly leak information about $b$ is $(c^*, t^*)$, but $c^*$ is encrypted under an IND-CPA secure cipher and $t^*$ is a MAC tag on a ciphertext that itself is indistinguishable from a tag on a random message (since $c^*$ was never queried to the MAC oracle in the relevant sense).

This is why EtM achieves **IND-CCA security** generically: it reduces the security of the composition directly to the IND-CPA security of encryption and the EUF-CMA security of the MAC, with no extra assumptions about either primitive.

---

## 6. Summary of Assumptions and Result

| Component | Required Security | Role in Proof |
|---|---|---|
| $\Pi_E$ (encryption) | IND-CPA secure | Games 1→2: hides the challenge message |
| $\Pi_M$ (MAC) | EUF-CMA secure | Games 0→1: prevents forgery of tags |
| $\Pi_M$ (MAC) | EUF-CMA secure | Games 2→3: tag on fresh ciphertext is indistinguishable from random |

**Result:** $\mathbf{Adv}_{\Pi_{\mathsf{EtM}}}^{\mathsf{ind-cca}}(\mathcal{A}) \leq \mathbf{Adv}_{\Pi_E}^{\mathsf{ind-cpa}}(\mathcal{B}_2) + \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{B}_1) + \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{B}_3)$, all negligible. ∎
