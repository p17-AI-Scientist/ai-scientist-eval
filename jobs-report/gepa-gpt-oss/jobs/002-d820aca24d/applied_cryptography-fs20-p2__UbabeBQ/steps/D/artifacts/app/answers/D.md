# Question D – Sketch proof that Encrypt‑then‑MAC (EtM) is generically secure

We are given two independent primitives:

* a symmetric encryption scheme \(\mathcal{E}=({\sf KGen}_E,{\sf Enc},{\sf Dec})\) that is **IND‑CPA** secure,
* a MAC scheme \(\mathcal{M}=({\sf KGen}_M,{\sf Tag},{\sf Vfy})\) that is **strongly unforgeable under chosen‑message attack** (UF‑CMA, sometimes called SUF‑CMA).

Both schemes use separate keys.  The combined key for the EtM construction is
\((k_E,k_M)\) with
\[k_E \gets {\sf KGen}_E(),\qquad k_M \gets {\sf KGen}_M().\]

The **Encrypt‑then‑MAC (EtM)** construction is defined as follows:

* **Encryption** \( {\sf Enc}^{\text{EtM}}_{k_E,k_M}(m) \)\
  1. Compute the ciphertext of the plaintext: \(c \gets {\sf Enc}_{k_E}(m)\).
  2. Compute a MAC over the *ciphertext*: \(t \gets {\sf Tag}_{k_M}(c)\).
  3. Output the authenticated pair \((c,t)\).
* **Decryption** \( {\sf Dec}^{\text{EtM}}_{k_E,k_M}(c,t) \)\
  1. Verify the MAC: if \({\sf Vfy}_{k_M}(c,t)=0\) output \(\bot\).
  2. Otherwise return the plaintext \(m \gets {\sf Dec}_{k_E}(c)\).

We must show that the resulting scheme \(\Pi^{\text{EtM}}\) is an **AE** scheme, i.e. it satisfies both IND‑CPA and INT‑CTXT, **for any** pair of component schemes satisfying the two assumptions above.  This property is what is meant by *generic security*.

---

## 1. IND‑CPA security of EtM

### Game definition
The IND‑CPA experiment for \(\Pi^{\text{EtM}}\) is the standard one: the adversary receives a key pair \((k_E,k_M)\) (or just the public parameters) and has access to an encryption oracle that returns authenticated ciphertexts \((c,t)\).  It eventually submits two equal‑length messages \(m_0,m_1\); the challenger chooses a random bit \(b\) and returns the challenge pair
\[(c^*,t^*) = ({\sf Enc}_{k_E}(m_b),\; {\sf Tag}_{k_M}({\sf Enc}_{k_E}(m_b))) .\]
The adversary outputs a guess \(b'\).  The advantage is
\[\Adv^{\text{ind\_cpa}}_{\Pi^{\text{EtM}}}(\mathcal{A}) = \big|\Pr[b'=b]-\tfrac12\big|.\]

### Reduction to IND‑CPA of \(\mathcal{E}\)
We build a simulator \(\mathcal{S}\) that uses an IND‑CPA challenger for the encryption scheme \(\mathcal{E}\) to play the IND‑CPA game for any PPT adversary \(\mathcal{A}\).

1. \(\mathcal{S}\) receives the encryption key \(k_E\) (or, more generally, oracle access to \({\sf Enc}_{k_E}(\cdot)\)) from its own IND‑CPA challenger.  It generates its own MAC key \(k_M \gets {\sf KGen}_M()\).
2. When \(\mathcal{A}\) asks for an encryption of a message \(m\), \(\mathcal{S}\) forwards \(m\) to the encryption challenger, obtains the ciphertext \(c\), computes \(t = {\sf Tag}_{k_M}(c)\), and returns \((c,t)\) to \(\mathcal{A}\).
3. When \(\mathcal{A}\) issues the challenge with messages \(m_0,m_1\), \(\mathcal{S}\) forwards them unchanged to its own IND‑CPA challenger, receives the challenge ciphertext \(c^*\) (which is \({\sf Enc}_{k_E}(m_b)\) for a random \(b\)), computes \(t^* = {\sf Tag}_{k_M}(c^*)\) and gives \((c^*,t^*)\) to \(\mathcal{A}\).
4. Finally \(\mathcal{S}\) outputs whatever guess \(\mathcal{A}\) outputs.

Because the MAC tag is a deterministic function of the ciphertext and the MAC key is independent of the encryption key, the view of \(\mathcal{A}\) in the simulated game is *identically distributed* to its view in the real EtM IND‑CPA game.  Hence any non‑negligible advantage of \(\mathcal{A}\) against EtM would translate into a non‑negligible advantage against the underlying encryption scheme, contradicting its IND‑CPA security.  Therefore
\[\Adv^{\text{ind\_cpa}}_{\Pi^{\text{EtM}}}(\mathcal{A}) \leq \Adv^{\text{ind\_cpa}}_{\mathcal{E}}(\mathcal{A}') + \text{negl}(\lambda),\]
where \(\mathcal{A}'\) is the simulator’s internal adversary and \(\lambda\) is the security parameter.  Since \(\mathcal{E}\) is IND‑CPA secure, the advantage of any PPT adversary against EtM is negligible.

---

## 2. INT‑CTXT (integrity) security of EtM

### Game definition
In the INT‑CTXT experiment for \(\Pi^{\text{EtM}}\), the adversary receives encryption‑oracle access (as above) and, after the query phase, outputs a candidate ciphertext pair \((c',t')\).  The experiment outputs **1** (a successful forgery) iff
* \({\sf Vfy}_{k_M}(c',t') = 1\) (the MAC accepts), and
* \(c'\) was **never** returned by the encryption oracle.
The advantage is just the probability of success.

### Reduction to MAC unforgeability
Assume there exists a PPT adversary \(\mathcal{A}\) that forges with non‑negligible probability \(\epsilon\).  We construct a MAC forger \(\mathcal{F}\) against \(\mathcal{M}\).

1. \(\mathcal{F}\) receives a MAC verification key \(k_M\) from its UF‑CMA challenger and is allowed to request tags on *any* messages of its choice.
2. \(\mathcal{F}\) generates an encryption key \(k_E \gets {\sf KGen}_E()\) (or obtains encryption‑oracle access to \(\mathcal{E}\); the encryption part is irrelevant for the reduction).
3. Whenever \(\mathcal{A}\) queries the EtM encryption oracle on a plaintext \(m\), \(\mathcal{F}\) computes \(c = {\sf Enc}_{k_E}(m)\) itself and asks its MAC challenger for a tag on \(c\).  The challenger returns \(t = {\sf Tag}_{k_M}(c)\).  \(\mathcal{F}\) returns \((c,t)\) to \(\mathcal{A}\).
4. After the query phase, \(\mathcal{A}\) outputs a candidate pair \((c',t')\).  \(\mathcal{F}\) checks whether \(c'\) was ever returned by the encryption oracle.  If it was, \(\mathcal{F}\) aborts (this case occurs with negligible probability because \(\mathcal{A}\) can repeat a previously seen ciphertext only to succeed trivially, which does not constitute a forgery).  Otherwise \(\mathcal{F}\) forwards \((c',t')\) to its MAC challenger as a *forgery attempt*.

If \(\mathcal{A}\) succeeds, then by definition \({\sf Vfy}_{k_M}(c',t')=1\) and \(c'\) was never queried for a tag, which is precisely a UF‑CMA forgery against \(\mathcal{M}\).  Hence the success probability of \(\mathcal{F}\) is at least \(\epsilon\) minus the negligible probability of accidental replay.  This contradicts the assumed strong unforgeability of the MAC.

Consequently any PPT adversary’s forging probability against EtM is negligible, i.e.
\[\Adv^{\text{int\_ctxt}}_{\Pi^{\text{EtM}}}(\mathcal{A}) \leq \Adv^{\text{ufcma}}_{\mathcal{M}}(\mathcal{F}) + \text{negl}(\lambda) = \text{negl}(\lambda).\]

---

## 3. Conclusion – generic security of EtM
We have shown:
* **Confidentiality** (IND‑CPA) of EtM reduces to IND‑CPA of the underlying encryption scheme.
* **Integrity** (INT‑CTXT) of EtM reduces to UF‑CMA (strong unforgeability) of the underlying MAC.
Both reductions are *black‑box*: they work for **any** IND‑CPA encryption and **any** strongly unforgeable MAC, without relying on additional algebraic properties (e.g., non‑malleability, length‑preserving encryption, etc.).
Therefore the Encrypt‑then‑MAC composition is **generically secure** as an authenticated‑encryption scheme.

---

### Formal statement
Let \(\mathcal{E}\) be any symmetric encryption scheme that is IND‑CPA secure and let \(\mathcal{M}\) be any MAC that is strongly UF‑CMA secure.  Then the EtM construction \(\Pi^{\text{EtM}}\) built from \(\mathcal{E}\) and \(\mathcal{M}\) is an AE scheme: for every PPT adversary \(\mathcal{A}\) we have
\[\Adv^{\text{ind\_cpa}}_{\Pi^{\text{EtM}}}(\mathcal{A}) \leq \text{negl}(\lambda),\quad\qquad
  \Adv^{\text{int\_ctxt}}_{\Pi^{\text{EtM}}}(\mathcal{A}) \leq \text{negl}(\lambda).\]
Thus EtM enjoys generic security.