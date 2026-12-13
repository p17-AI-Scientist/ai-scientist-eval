# Problem 2 – Question D (6 points)

## Sketch proof that **Encrypt‑then‑MAC (EtM)** is generically secure as an Authenticated‑Encryption (AE) scheme

We consider two black‑box primitives:

* **Encryption scheme** $\Pi_E=(\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})$ that is **IND‑CPA** secure (confidentiality against chosen‑plaintext attacks).  No integrity property is required of $\Pi_E$.
* **MAC scheme** $\Pi_M=(\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})$ that is **UNF‑CMA** (unforgeable under chosen‑message attacks).
* Keys are generated independently: $(k_E,k_M)\gets (\mathsf{KGen}_E(1^\lambda),\mathsf{KGen}_M(1^\lambda))$.

The **EtM construction** $\Pi_{\text{EtM}}$ is defined as:

* **Encryption** on a message $m$: 
  1. $c\gets \mathsf{Enc}_{k_E}(m)$
  2. $\tau\gets \mathsf{Tag}_{k_M}(c)$
  3. Output the pair $(c,\tau)$.
* **Decryption** on a pair $(c,\tau)$:
  1. If $\mathsf{Vfy}_{k_M}(c,\tau)=\bot$ output $\bot$.
  2. Otherwise return $m\gets \mathsf{Dec}_{k_E}(c)$.

We show that $\Pi_{\text{EtM}}$ satisfies both **INT‑CTXT** (ciphertext integrity) and **IND‑CCA** (indistinguishability under chosen‑ciphertext attacks).  Because IND‑CCA implies IND‑CPA, the scheme is an AE scheme.

---

### 1. Integrity of ciphertexts (INT‑CTXT)
**Game.** The adversary $\mathcal A$ receives an encryption oracle that returns fresh pairs $(c,\tau)$.  It also receives a decryption oracle that returns $\bot$ on any input whose tag does not verify.  After any number of queries, $\mathcal A$ outputs a candidate pair $(c^*,\tau^*)$.  $\mathcal A$ wins if:
1. $\mathsf{Vfy}_{k_M}(c^*,\tau^*)=\text{accept}$, and
2. $c^*$ was never output by the encryption oracle.

**Reduction to MAC unforgeability.**
Assume there exists a PPT adversary $\mathcal A$ that wins the INT‑CTXT game with advantage $\epsilon$.  We build a PPT forger $\mathcal F$ against the MAC $\Pi_M$:

1. $\mathcal F$ receives a MAC key $k_M$ (the MAC challenger’s secret) and has access to a tagging oracle $\mathsf{Tag}_{k_M}(\cdot)$.  $\mathcal F$ generates its own encryption key $k_E$ by running $\mathsf{KGen}_E$.
2. To simulate the encryption oracle for $\mathcal A$, $\mathcal F$ on input $m$ computes $c\gets \mathsf{Enc}_{k_E}(m)$, queries its tagging oracle for $\tau\gets \mathsf{Tag}_{k_M}(c)$, and returns $(c,\tau)$.
3. The decryption oracle is simulated by checking $\mathsf{Vfy}_{k_M}(c,\tau)$.  Since $\mathcal F$ knows $k_M$, it can evaluate $\mathsf{Vfy}$ directly; if it accepts, it returns $\mathsf{Dec}_{k_E}(c)$, otherwise $\bot$.
4. Finally $\mathcal A$ outputs $(c^*,\tau^*)$.  Because $c^*$ was never previously encrypted, $\mathcal F$ has never queried its tagging oracle on $c^*$.  Moreover $\mathsf{Vfy}_{k_M}(c^*,\tau^*)$ accepted, so $\tau^*$ is a valid MAC tag on a *new* message $c^*$.
5. $\mathcal F$ outputs $(c^*,\tau^*)$ as a forgery against the MAC.

If $\mathcal A$ wins with probability $\epsilon$, then $\mathcal F$ forges with the same probability.  This contradicts UNF‑CMA security unless $\epsilon$ is negligible.  Hence $\Pi_{\text{EtM}}$ satisfies INT‑CTXT.

---

### 2. Indistinguishability under chosen‑ciphertext attacks (IND‑CCA)
**Game.** In the IND‑CCA game the adversary $\mathcal A$ obtains:
* an encryption oracle $\mathsf{Enc}_{k_E,k_M}(\cdot)$, and
* a decryption oracle that refuses to decrypt the *challenge* ciphertext.
It must distinguish which of two chosen messages $m_0,m_1$ was encrypted.

**Reduction to IND‑CPA and MAC unforgeability.**
Assume there exists a PPT adversary $\mathcal A$ that breaks IND‑CCA with advantage $\epsilon$.  We construct two hybrid games.

*Hybrid $H_0$* – the real IND‑CCA game.

*Hybrid $H_1$* – same as $H_0$ except that the decryption oracle first checks the MAC; if the tag is invalid, it returns $\bot$ without invoking $\mathsf{Dec}$.  Because $\Pi_{\text{EtM}}$ already does this, $H_0$ and $H_1$ are identical.

*Hybrid $H_2$* – replace the encryption of the challenge message by an encryption of a *random* string of the same length, but keep the MAC computed on that ciphertext.  Since the MAC is a deterministic function of the ciphertext, the tag stays consistent.

**Step 1: $H_0 \leftrightarrow H_1$.** Trivial – they are the same definition.

**Step 2: $H_1 \leftrightarrow H_2$.** The only difference is that the challenger now encrypts a random plaintext $r$ (independent of $b$) instead of $m_b$.  If $\mathcal A$ can distinguish $H_1$ from $H_2$ with non‑negligible advantage, we can build a PPT distinguisher $\mathcal D$ that breaks IND‑CPA of $\Pi_E$:

1. $\mathcal D$ receives an IND‑CPA challenge ciphertext $c^*$ that is either $\mathsf{Enc}_{k_E}(m_b)$ or $\mathsf{Enc}_{k_E}(r)$.  $\mathcal D$ computes $\tau^* = \mathsf{Tag}_{k_M}(c^*)$ (using its MAC key) and forwards $(c^*,\tau^*)$ as the challenge ciphertext to $\mathcal A$.
2. All other oracle queries are answered exactly as in $H_1$ (the MAC is computed on the ciphertexts before they are returned).
3. When $\mathcal A$ outputs a guess $b'$, $\mathcal D$ outputs the same guess as its IND‑CPA challenge answer.

Thus any advantage of $\mathcal A$ in distinguishing $H_1$ from $H_2$ translates directly into an IND‑CPA advantage against $\Pi_E$, contradicting its IND‑CPA security unless that advantage is negligible.

**Step 3: $H_2$ is indistinguishable from a random guess.** In $H_2$ the challenge ciphertext encrypts a random value independent of $b$, so the distribution of the challenge is independent of which of $m_0,m_1$ was chosen.  Therefore any adversary’s success probability is exactly $1/2$.

Putting the hybrids together, we have:
\[\Pr[\mathcal A\text{ wins in }H_0] - \tfrac12 \leq \text{Adv}_{\text{IND‑CPA}}^{\Pi_E}(\cdot) + \text{Adv}_{\text{UNF‑CMA}}^{\Pi_M}(\cdot).\]
Both terms are negligible by assumption, so the overall IND‑CCA advantage of $\mathcal A$ is negligible.  Consequently $\Pi_{\text{EtM}}$ is IND‑CCA secure.

---

## 3. Conclusion
If the underlying encryption scheme is IND‑CPA secure and the MAC scheme is UNF‑CMA secure, then the Encrypt‑then‑MAC composition satisfies:
* **INT‑CTXT** – by a direct reduction to MAC unforgeability, and
* **IND‑CCA** – by a hybrid argument reducing any CCA attack to an IND‑CPA attack on the encryption scheme (the MAC only ever protects the ciphertext and is never a source of leakage).
Hence $\Pi_{\text{EtM}}$ is *generically* secure as an authenticated‑encryption scheme; the proof uses only the two standard black‑box security assumptions and does not depend on any special structure of the primitives.