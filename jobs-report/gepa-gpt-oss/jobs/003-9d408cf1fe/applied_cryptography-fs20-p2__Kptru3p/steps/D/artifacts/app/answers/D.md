# Problem 2 – Question D

**Sketch proof that Encrypt‑then‑Mac (EtM) is generically secure as an Authenticated Encryption (AE) scheme**

---

## 1. Statement of the theorem
Let
* \(\mathcal{E}= (\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) be a symmetric encryption scheme that is **IND‑CPA secure**.
* \(\mathcal{M}= (\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\) be a MAC that is **strongly unforgeable under chosen‑message attacks (SUF‑CMA)**.
Define the **Encrypt‑then‑Mac (EtM)** construction:\
*Key generation*:  \(k_E \gets \mathsf{KGen}_E();\; k_M \gets \mathsf{KGen}_M().\)
*Encryption* on a message \(m\):
\[ c \gets \mathsf{Enc}_{k_E}(m),\qquad t \gets \mathsf{Tag}_{k_M}(c),\qquad \text{output } (c, t).\]
*Decryption* on a pair \((c,t)\):
\[ \text{if } \mathsf{Vfy}_{k_M}(c,t)=0 \text{ then return } \bot;\; \text{else return } \mathsf{Dec}_{k_E}(c).\]

**Claim**: The EtM construction is an **AE scheme**, i.e., it satisfies both IND‑CPA confidentiality and INT‑CTXT integrity, *provided only* the above two assumptions.  No further structural properties of \(\mathcal{E}\) or \(\mathcal{M}\) are required; hence the construction is *generically secure*.

---

## 2. Proof sketch – IND‑CPA security
We show that any PPT adversary \(\mathcal{A}\) that breaks IND‑CPA for EtM can be used to break IND‑CPA for the underlying encryption scheme.

### Reduction
*Given*: an IND‑CPA challenger for \(\mathcal{E}\) that supplies a secret key \(k_E\) and answers encryption queries.
*Goal*: simulate the EtM environment for \(\mathcal{A}\) without knowing the MAC key \(k_M\).

**Simulation**
1. Generate a MAC key \(k_M \gets \mathsf{KGen}_M()\) *internally* (the reduction knows it).  The MAC algorithm will be used only to tag ciphertexts that the reduction can compute.
2. When \(\mathcal{A}\) issues an encryption query on a message \(m\), forward \(m\) to the IND‑CPA challenger and receive a ciphertext \(c\).  Compute the tag \(t = \mathsf{Tag}_{k_M}(c)\) and return \((c,t)\) to \(\mathcal{A}\).
3. For the challenge phase, \(\mathcal{A}\) supplies two equal‑length messages \(m_0,m_1\).  The reduction forwards them to the IND‑CPA challenger, receives the challenge ciphertext \(c^* = \mathsf{Enc}_{k_E}(m_b)\), tags it \(t^* = \mathsf{Tag}_{k_M}(c^*)\), and returns \((c^*,t^*)\) to \(\mathcal{A}\).
4. All further encryption queries are handled as in step 2.  Finally, \(\mathcal{A}\) outputs a guess \(b'\).  The reduction outputs \(b'\) as its own guess for the IND‑CPA game.

**Analysis**
* The view of \(\mathcal{A}\) in the simulated game is *identical* to its view in a real EtM execution, because the tag is a deterministic function of the ciphertext and the reduction uses the genuine MAC key.
* Consequently, \(\Pr[\mathcal{A}\text{ guesses }b]_{\text{real}} = \Pr[\mathcal{A}\text{ guesses }b]_{\text{sim}}.
* The reduction’s success probability in the IND‑CPA game equals \(\Pr[b'=b]\).  Therefore the advantage of \(\mathcal{A}\) against EtM is exactly its advantage against the underlying encryption scheme:
\[ \operatorname{Adv}^{\text{IND‑CPA}}_{\text{EtM},\mathcal{A}} = \operatorname{Adv}^{\text{IND‑CPA}}_{\mathcal{E},\mathcal{B}}.\]
* Since \(\mathcal{E}\) is IND‑CPA secure, this advantage is negligible for any PPT \(\mathcal{A}\).  Hence EtM inherits IND‑CPA security.

---

## 3. Proof sketch – INT‑CTXT security (ciphertext integrity)
We prove that any PPT adversary \(\mathcal{F}\) that forges a fresh, valid ciphertext‑tag pair for EtM can be turned into a forger against the MAC.

### Reduction
*Given*: a SUF‑CMA challenger for the MAC \(\mathcal{M}\) that provides a secret MAC key \(k_M\) and answers *tag* queries on messages of the adversary’s choice.
*Goal*: simulate the EtM environment for \(\mathcal{F}\) without knowing the encryption key \(k_E\).

**Simulation**
1. Generate an encryption key \(k_E \gets \mathsf{KGen}_E()\) *internally* (the reduction knows it).  The encryption algorithm will be used to produce ciphertexts for the learner.
2. When \(\mathcal{F}\) requests an encryption of a plaintext \(m\):
   * Compute \(c = \mathsf{Enc}_{k_E}(m)\).
   * Query the MAC challenger for a tag on the *ciphertext* \(c\); obtain \(t = \mathsf{Tag}_{k_M}(c)\).
   * Return the pair \((c,t)\) to \(\mathcal{F}\).
3. After the learning phase, \(\mathcal{F}\) outputs a candidate forgery \((c^*, t^*)\).
4. The reduction checks whether \(c^*\) was ever returned by its own encryption oracle.  If **yes**, the forgery is trivial and the reduction aborts (the adversary did not produce a *new* ciphertext).  If **no**, the reduction forwards \((c^*, t^*)\) to the MAC challenger as a *tag‑forgery* attempt.
   * The challenger verifies whether \(t^*\) is a valid MAC on \(c^*\) and whether \(c^*\) was never previously queried for a tag.  If the MAC challenger accepts, the reduction outputs *success*; otherwise it outputs *failure*.

### Analysis
* By construction, any successful forgery against EtM must consist of a ciphertext \(c^*\) that was not previously output by the encryption oracle (otherwise \(\mathcal{F}\) would not win the INT‑CTXT game).  Hence the reduction’s check guarantees that the MAC challenger sees a *new* message, satisfying the SUF‑CMA definition.
* If \((c^*, t^*)\) is accepted by the EtM decryption algorithm, then \(\mathsf{Vfy}_{k_M}(c^*, t^*) = 1\).  Consequently the MAC challenger would also accept the pair as a valid tag on a fresh message, i.e., a successful MAC forgery.
* Therefore the advantage of \(\mathcal{F}\) in breaking INT‑CTXT for EtM is **identical** to the advantage of the reduction in breaking SUF‑CMA for the MAC:
\[ \operatorname{Adv}^{\text{INT‑CTXT}}_{\text{EtM},\mathcal{F}} = \operatorname{Adv}^{\text{SUF‑CMA}}_{\mathcal{M},\mathcal{R}}.\]
* Since the MAC is assumed strongly unforgeable, this advantage is negligible for any PPT \(\mathcal{F}\).  Hence EtM provides INT‑CTXT security.

---

## 4. Conclusion
Because the two reductions are *tight* (the adversary’s advantage is preserved) and rely solely on the IND‑CPA property of the encryption scheme and the strong unforgeability of the MAC, we obtain the following theorem:

> **The Encrypt‑then‑Mac construction is generically secure as an Authenticated Encryption scheme**: for every PPT adversary \(\mathcal{A}\) attacking EtM, there exist PPT reductions \(\mathcal{B},\mathcal{R}\) such that
> \[ \operatorname{Adv}^{\text{AE}}_{\text{EtM},\mathcal{A}}(\lambda) \le \operatorname{Adv}^{\text{IND‑CPA}}_{\mathcal{E},\mathcal{B}}(\lambda) + \operatorname{Adv}^{\text{SUF‑CMA}}_{\mathcal{M},\mathcal{R}}(\lambda) ,\]
> and both terms on the right‑hand side are negligible by assumption.  Consequently the left‑hand side is negligible, establishing AE security.

---

*End of answer.*