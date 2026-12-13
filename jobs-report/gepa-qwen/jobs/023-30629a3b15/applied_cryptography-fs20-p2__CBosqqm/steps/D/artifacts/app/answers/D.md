# Problem 2D: Proof Sketch — EtM Is Generically Secure

## Theorem

Let $\mathcal{SE} = (\mathcal{K}_E, \mathcal{E}, \mathcal{D})$ be an IND-CPA secure symmetric encryption scheme and let $\mathcal{M} = (\mathcal{K}_M, \mathcal{T}, \mathcal{V})$ be an SUF-CMA (strongly unforgeable under chosen-message attack) secure MAC. Then the **Encrypt-then-MAC (EtM)** composition $\mathcal{AE} = (\mathcal{K}, \mathcal{E}, \mathcal{D})$ defined in Problem 2B is **IND-CCA2 secure**.

In other words, EtM is **generically secure**: the claim holds for *any* IND-CPA secure encryption scheme and *any* SUF-CMA secure MAC scheme.

## Proof Sketch

We prove the theorem via a **sequence of games**. Let $\mathcal{A}$ be an arbitrary PPT adversary against the IND-CCA2 security of the EtM scheme. We construct a sequence of experiments $\mathsf{Game}_0, \mathsf{Game}_1, \mathsf{Game}_2, \mathsf{Game}_3$ and bound the adversary's advantage in each transition.

### Game 0: The Real IND-CCA2 Experiment

This is the standard IND-CCA2 experiment for EtM. The adversary $\mathcal{A}$ is given access to an encryption oracle $\mathcal{O}_E(\cdot)$ and a decryption oracle $\mathcal{O}_D(\cdot)$, chooses two equal-length messages $m_0, m_1$, receives the challenge $(C^*, \tau^*) = (\mathcal{E}_{k_E}(m_b), \mathcal{T}_{k_M}(C^*))$, and outputs a bit $b'$. The adversary **wins** if $b' = b$. The advantage is:

$$\mathsf{Adv}^{\mathsf{Game}_0}(\lambda) \;=\; \left|\, \Pr[b' = b] - \tfrac{1}{2} \,\right|$$

### Game 1: Abort on Forgery

Game 1 is identical to Game 0, except that we **abort** and set the adversary's output to random if the adversary produces a **forgery**. Formally, a forgery occurs if, at any point during the interaction, $\mathcal{A}$ obtains a pair $(C, \tau)$ such that:

- $\mathcal{V}_{k_M}(C, \tau) = 1$ (the tag is valid), and
- $C$ was **never** output by the encryption oracle $\mathcal{O}_E(\cdot)$.

By definition, such a forgery is a successful attack against the SUF-CMA security of the MAC $\mathcal{M}$. We can construct an adversary $\mathcal{B}_{\mathsf{MAC}}$ against the SUF-CMA security of $\mathcal{M}$ that simulates Game 1 for $\mathcal{A}$ and outputs a forgery whenever $\mathcal{A}$ produces one:

- $\mathcal{B}_{\mathsf{MAC}}$ obtains a MAC key $k_M$ from its SUF-CMA challenger and an encryption key $k_E$ independently.
- $\mathcal{B}_{\mathsf{MAC}}$ answers $\mathcal{A}$'s encryption query $m$ by computing $C = \mathcal{E}_{k_E}(m)$ and $\tau = \mathcal{T}_{k_M}(C)$, returning $(C, \tau)$.
- $\mathcal{B}_{\mathsf{MAC}}$ answers $\mathcal{A}$'s decryption query $(C', \tau')$ by computing $m' = \mathcal{D}_{k_E}(C')$ and checking $V_{k_M}(C', \tau')$. If the tag is invalid, return $\bot$; otherwise return $m'$.
- When $\mathcal{A}$ produces a new valid pair $(C, \tau)$ (i.e., a forgery), $\mathcal{B}_{\mathsf{MAC}}$ outputs $(C, \tau)$ to its SUF-CMA challenger.

Therefore:

$$\left|\, \Pr[b' = b \mid \mathsf{Game}_1] - \Pr[b' = b \mid \mathsf{Game}_0] \,\right| \;\le\; \mathsf{Adv}_{\mathcal{M},\,\mathcal{B}_{\mathsf{MAC}}}^{\mathsf{suf-cma}}(\lambda)$$

Since $\mathcal{M}$ is SUF-CMA secure, this difference is negligible.

### Game 2: Replace the Challenge Ciphertext with an Encryption of Random

In Game 2, the challenge ciphertext $(C^*, \tau^*)$ is replaced with $(C^*, \tau^*) = (\mathcal{E}_{k_E}(r), \mathcal{T}_{k_M}(\mathcal{E}_{k_E}(r)))$, where $r$ is a random message of the same length as $m_0$ and $m_1$.

We first observe that by the triangle inequality, it suffices to bound the transition from Game 0 (challenge is $\mathcal{E}_{k_E}(m_b)$) to a variant where the challenge is $\mathcal{E}_{k_E}(m_0)$ (fixed to one of the two messages). This transition is directly bounded by the **IND-CPA security** of $\mathcal{SE}$, because from the adversary's perspective, the only difference is whether $b = 0$ or $b = 1$, and the decryption oracle is uninformative (see below).

More precisely, we claim that the transition from Game 1 to Game 2 is also bounded by the IND-CPA advantage. To see this, consider the following: in Game 1, no forgery has occurred, so the decryption oracle never returns useful new information — it only returns previously known plaintexts or $\bot$. The adversary's view is therefore identical to having access only to an IND-CPA encryption oracle (which returns ciphertexts with valid MAC tags) and an uninformative decryption oracle. The challenge is then $\mathcal{E}_{k_E}(m_b)$, which by IND-CPA security is indistinguishable from $\mathcal{E}_{k_E}(r)$ for a random message $r$.

Formally, we construct a simulator $\mathcal{B}_{\mathsf{IND}}$ that breaks the IND-CPA security of $\mathcal{SE}$ by embedding $\mathcal{A}$ as a subroutine:

- $\mathcal{B}_{\mathsf{IND}}$ receives an IND-CPA challenge from its own encryption scheme challenger.
- For $\mathcal{A}$'s encryption query $m$, $\mathcal{B}_{\mathsf{IND}}$ computes $\tau = \mathcal{T}_{k_M}(C)$ (using its MAC key) and returns $(C, \tau)$.
- For $\mathcal{A}$'s decryption query $(C', \tau')$, $\mathcal{B}_{\mathsf{IND}}$ first checks $V_{k_M}(C', \tau')$. If invalid, return $\bot$. If valid, compute $m' = \mathcal{D}_{k_E}(C')$. (Note: In the IND-CPA reduction, we do not need to actually implement decryption perfectly, because the IND-CPA challenger never encrypts challenge-like queries; any decryption query $C'$ that was not produced by the encryption oracle cannot have a valid tag with non-negligible probability by SUF-CMA security.)
- When $\mathcal{A}$ submits $m_0, m_1$, $\mathcal{B}_{\mathsf{IND}}$ forwards them to its IND-CPA challenger. The challenger returns $C^*$, which is either $\mathcal{E}_{k_E}(m_0)$, $\mathcal{E}_{k_E}(m_1)$, or $\mathcal{E}_{k_E}(r)$.
- $\mathcal{B}_{\mathsf{IND}}$ computes $\tau^* = \mathcal{T}_{k_M}(C^*)$ and returns $(C^*, \tau^*)$ to $\mathcal{A}$.
- If $\mathcal{A}$ outputs $b' = b$, $\mathcal{B}_{\mathsf{IND}}$ outputs 0 (real); otherwise 1.

Thus:

$$\left|\, \Pr[b' = b \mid \mathsf{Game}_2] - \Pr[b' = b \mid \mathsf{Game}_1] \,\right| \;\le\; \mathsf{Adv}_{\mathcal{SE},\,\mathcal{B}_{\mathsf{IND}}}^{\mathsf{ind-cpa}}(\lambda)$$

Since $\mathcal{SE}$ is IND-CPA secure, this difference is negligible.

### Game 3: The Advantage Is Zero

In Game 2, the challenge ciphertext $(C^*, \tau^*) = (\mathcal{E}_{k_E}(r), \mathcal{T}_{k_M}(C^*))$ is a function of a **random** message $r$ that is independent of the challenge bit $b$. The decryption oracle, by the analysis in Game 1, is uninformative (it returns $\bot$ or previously known values). Therefore, $\mathcal{A}$ has **no information** about $b$ and must guess randomly:

$$\Pr[b' = b \mid \mathsf{Game}_3] \;=\; \tfrac{1}{2}$$

and:

$$\mathsf{Adv}^{\mathsf{Game}_3}(\lambda) \;=\; 0$$

Note that Game 2 and Game 3 are identical from $\mathcal{A}$'s perspective; the difference is only in our analysis. Since $r$ is chosen independently of $m_0, m_1, b$, the adversary's output $b'$ is independent of $b$ in this game.

## Conclusion

By the triangle inequality over the four games:

$$\mathsf{Adv}_{\mathcal{AE},\,\mathcal{A}}^{\mathsf{ind-cca2}}(\lambda) \;\le\; \mathsf{Adv}_{\mathcal{SE},\,\mathcal{B}_{\mathsf{IND}}}^{\mathsf{ind-cpa}}(\lambda) \;+\; \mathsf{Adv}_{\mathcal{M},\,\mathcal{B}_{\mathsf{MAC}}}^{\mathsf{suf-cma}}(\lambda) \;+\; 0$$

Since both $\mathcal{SE}$ is IND-CPA secure and $\mathcal{M}$ is SUF-CMA secure, both terms on the right-hand side are negligible in $\lambda$. Therefore, the EtM composition $\mathcal{AE}$ is **IND-CCA2 secure**.

Since the proof holds for **any** IND-CPA secure encryption scheme and **any** SUF-CMA secure MAC scheme, the EtM construction is **generically secure**.

---

*This result was first proven by Bellare and Namprempre (2000), who showed that EtM is the only one of the three standard compositions (EtM, MtE, E&M) that achieves generic security.*
