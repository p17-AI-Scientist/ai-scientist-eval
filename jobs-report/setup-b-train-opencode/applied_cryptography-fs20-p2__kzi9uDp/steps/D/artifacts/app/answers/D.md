# Question D – Sketch proof that Encrypt‑then‑MAC (EtM) is generically secure

## 1. Statement of the theorem
Let
- $\mathcal{E}= (KGen_E,\;Enc,\;Dec)$ be a **symmetric encryption scheme** that is **IND‑CPA secure**.
- $\mathcal{M}= (KGen_M,\;Tag,\;Vfy)$ be a **message‑authentication code** that is **strongly unforgeable** (SUF‑CMA).
Define the **Encrypt‑then‑MAC** composition $\mathcal{C}= (KGen,\;Enc',\;Dec')$ as:
1. **Key generation**: run $k_E \leftarrow KGen_E$ and $k_M \leftarrow KGen_M$ and output $k=(k_E,k_M)$.
2. **Encryption** on a plaintext $m$ (with optional randomness $r$):
   $c \leftarrow Enc_{k_E}(m; r)$,
   $t \leftarrow Tag_{k_M}(c)$,
   output the pair $(c,t)$.
3. **Decryption** on a received pair $(c,t)$:
   if $Vfy_{k_M}(c,t)=\text{false}$ then output $\bot$;
   else output $Dec_{k_E}(c)$.

**Theorem.** The construction $\mathcal{C}$ is a secure **authenticated‑encryption (AE)** scheme: it satisfies
- **IND‑CPA** (indistinguishability under chosen‑plaintext attacks), and
- **INT‑CTXT** (integrity of ciphertexts, equivalently IND‑CCA).
The reduction loses at most a negligible additive term in the security parameter $\lambda$.  The result is *generic*: it holds for **any** encryption scheme that is IND‑CPA and **any** MAC that is SUF‑CMA.

## 2. Proof structure
We prove the two security properties separately by reductions to the underlying primitives.

### 2.1. IND‑CPA security of EtM
Consider the IND‑CPA game for $\mathcal{C}$.  The adversary $\mathcal{A}$ receives an encryption oracle for $\mathcal{C}$ and eventually outputs two equal‑length messages $m_0,m_1$.  The challenger selects $b\leftarrow\{0,1\}$ and returns the challenge ciphertext $(c^*,t^*)$ where
$$c^* \leftarrow Enc_{k_E}(m_b; r),\qquad t^* \leftarrow Tag_{k_M}(c^*).$$
The adversary may continue to query the encryption oracle (but never the decryption oracle) and finally guesses $\hat b$.

**Reduction to IND‑CPA of $\mathcal{E}$.**
We build an IND‑CPA adversary $\mathcal{B}$ against $\mathcal{E}$ that uses $\mathcal{A}$ as a sub‑routine.
- $\mathcal{B}$ runs $k_M \leftarrow KGen_M$ on its own.
- It forwards any encryption query $(m)$ made by $\mathcal{A}$ to its own IND‑CPA challenger, receiving a ciphertext $c$; it then computes $t=Tag_{k_M}(c)$ and returns $(c,t)$ to $\mathcal{A}$.
- When $\mathcal{A}$ issues the challenge pair $(m_0,m_1)$, $\mathcal{B}$ forwards $(m_0,m_1)$ to the IND‑CPA challenger and receives the challenge ciphertext $c^*$.  It tags it as $t^*=Tag_{k_M}(c^*)$ and gives $(c^*,t^*)$ to $\mathcal{A}$.
- All further encryption queries are answered exactly as before.
- Finally $\mathcal{B}$ outputs $\hat b$, the guess of $\mathcal{A}$.

Because $\mathcal{B}$ uses the *same* MAC key $k_M$ for all encryptions, the view of $\mathcal{A}$ is perfectly distributed as in the real EtM game, provided the challenger of $\mathcal{E}$ is using a genuine IND‑CPA encryption oracle.  Therefore
$$\operatorname{Adv}^{ind\_cpa}_{\mathcal{C}}(\mathcal{A}) = \operatorname{Adv}^{ind\_cpa}_{\mathcal{E}}(\mathcal{B}).$$
Consequently, if $\mathcal{E}$ is IND‑CPA secure, any PPT $\mathcal{A}$ has only negligible advantage, establishing IND‑CPA for EtM.

### 2.2. INT‑CTXT (ciphertext integrity) of EtM
The INT‑CTXT game proceeds as follows:
1. The challenger runs $k \leftarrow KGen$ and gives $\mathcal{A}$ access to the encryption oracle $Enc'_{k}$.
2. $\mathcal{A}$ may obtain any number of valid ciphertext‑tag pairs $(c_i,t_i)$.
3. Eventually $\mathcal{A}$ outputs a fresh ciphertext $c^*$ (i.e., $c^*$ was never returned by the encryption oracle) together with a tag $t^*$.
4. The challenger decrypts $c^*$; if $Dec_{k_E}(c^*)=\bot$ or $Vfy_{k_M}(c^*,t^*)=\text{false}$ it outputs 0, otherwise it outputs 1.
The adversary wins if the output is 1.

**Reduction to MAC unforgeability.**
We construct a forger $\mathcal{F}$ against the MAC $\mathcal{M}$.
- $\mathcal{F}$ receives a MAC verification key $k_M$ from its own SUF‑CMA challenger.
- $\mathcal{F}$ runs $k_E \leftarrow KGen_E$ on its own.
- Whenever $\mathcal{A}$ asks the encryption oracle for a message $m$, $\mathcal{F}$ computes $c \leftarrow Enc_{k_E}(m; r)$ (using its own randomness) and forwards $c$ to the MAC challenger to obtain a tag $t=Tag_{k_M}(c)$.  It returns $(c,t)$ to $\mathcal{A}$.
- When $\mathcal{A}$ finally outputs a candidate pair $(c^*,t^*)$, $\mathcal{F}$ outputs exactly this pair to its MAC challenger as a forgery attempt.

Why is this a valid MAC forgery?
- By construction, $c^*$ was never previously given to $\mathcal{A}$ by the encryption oracle, because the INT‑CTXT game aborts if $c^*$ equals any earlier ciphertext.  Hence $c^*$ was never queried to the MAC challenger for a tag.
- If $\mathcal{A}$ wins the INT‑CTXT game, then $Vfy_{k_M}(c^*,t^*)=\text{true}$ and $Dec_{k_E}(c^*)\neq \bot$.  Therefore $t^*$ is a *valid* tag for a *new* message $c^*$, i.e., a successful forgery against $\mathcal{M}$.
Thus
$$\operatorname{Adv}^{int\_ctxt}_{\mathcal{C}}(\mathcal{A}) \le \operatorname{Adv}^{forge}_{\mathcal{M}}(\mathcal{F}).$$
Since $\mathcal{M}$ is assumed strongly unforgeable, the right‑hand side is negligible, and so is the left‑hand side.

### 2.3. From INT‑CTXT to IND‑CCA
It is a standard result that for symmetric AE schemes, IND‑CCA security is equivalent to IND‑CPA $+$ INT‑CTXT.  Because we have shown both components, EtM is IND‑CCA secure as well.

## 3. Security assumptions recap
The proof only uses the following assumptions about the components:
1. **Encryption** $\mathcal{E}$ is IND‑CPA secure (no ciphertext‑authentication property needed).
2. **MAC** $\mathcal{M}$ is strongly unforgeable under chosen‑message attacks (SUF‑CMA).  Determinism of the MAC is implicit (a MAC outputs a fixed tag for a given key and message).  No special structure of the ciphertext (e.g., length‑preserving, presence of a nonce) is required.
No additional assumptions—such as CCA security of $\mathcal{E}$, a specific mode of operation, or any algebraic relation between $Enc$ and $Tag$—are needed.  Hence the result is *generic*.

## 4. Conclusion
Under the stated, standard assumptions, the Encrypt‑then‑MAC composition transforms any IND‑CPA encryption scheme and any strongly unforgeable MAC into a fully secure authenticated‑encryption scheme.  The proof proceeds by two simple reductions: IND‑CPA of the composition reduces to IND‑CPA of the encryption primitive, and INT‑CTXT reduces to MAC unforgeability.  Consequently, EtM enjoys generic security in the black‑box sense, making it the preferred method for building AE from separate encryption and MAC components.