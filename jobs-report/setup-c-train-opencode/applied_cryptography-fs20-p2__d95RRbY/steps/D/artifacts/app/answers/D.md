# Problem 2 – Question D (6 points)

## Statement
Let
\[\Pi_E = (\mathsf{KGen}_E,\,\mathsf{Enc},\,\mathsf{Dec})\]
be a symmetric encryption scheme that is **IND‑CPA** secure, and
\[\Pi_M = (\mathsf{KGen}_M,\,\mathsf{Tag},\,\mathsf{Vfy})\]
be a MAC that is **EUF‑CMA** secure (existentially unforgeable under chosen‑message attack).
Define the **Encrypt‑then‑MAC (EtM)** composition \(\Pi_{EtM}\) as follows:

* **Key generation**
  \[ (K_E,K_M) \leftarrow (\mathsf{KGen}_E(1^\lambda),\,\mathsf{KGen}_M(1^\lambda)). \]
* **Encryption**
  \[ C \gets \mathsf{Enc}_{K_E}(AD,M),\qquad T \gets \mathsf{Tag}_{K_M}(C),\qquad \mathsf{AEEnc}_{K_E,K_M}(AD,M) := (C,T). \]
* **Decryption**
  \[\text{if } \neg\mathsf{Vfy}_{K_M}(C,T) \text{ then output } \bot;\]
  \[\text{else } M \gets \mathsf{Dec}_{K_E}(AD,C);\]
  output \(M\).

We show that \(\Pi_{EtM}\) is a **generic authenticated‑encryption** scheme, i.e. it satisfies both IND‑CPA and INT‑CTXT security for *any* underlying \(\Pi_E\) and \(\Pi_M\) that meet the above assumptions.
---
## Proof Sketch
The proof proceeds in two parts, each reducing the adversary against \(\Pi_{EtM}\) to an adversary against one of the component schemes.

### 1. Confidentiality (IND‑CPA) of \(\Pi_{EtM}\)
**Goal:** For any PPT adversary \(\mathcal{A}\) against the IND‑CPA game of \(\Pi_{EtM}\) we construct a PPT adversary \(\mathcal{B}\) against the IND‑CPA game of \(\Pi_E\) such that
\[\mathrm{Adv}^{\text{IND‑CPA}}_{\Pi_{EtM}}(\mathcal{A}) \le \mathrm{Adv}^{\text{IND‑CPA}}_{\Pi_E}(\mathcal{B}).\]

*Construction of \(\mathcal{B}\):*
1. \(\mathcal{B}\) receives a challenge key \(K_E\) from the IND‑CPA game of \(\Pi_E\).
2. It generates its own MAC key \(K_M \leftarrow \mathsf{KGen}_M(1^\lambda)\).
3. It simulates the encryption oracle for \(\mathcal{A}\): when \(\mathcal{A}\) asks for an encryption of \((AD,M)\), \(\mathcal{B}\) forwards \((AD,M)\) to its own IND‑CPA challenger, obtains the ciphertext \(C\), tags it as \(T\gets \mathsf{Tag}_{K_M}(C)\), and returns \((C,T)\) to \(\mathcal{A}\).
4. When \(\mathcal{A}\) issues its challenge query \((AD,M_0,M_1)\), \(\mathcal{B}\) forwards \((AD,M_0,M_1)\) to the IND‑CPA challenger, receives the challenge ciphertext \(C^*\) (which is an encryption of either \(M_0\) or \(M_1\)), tags it with \(T^*\gets \mathsf{Tag}_{K_M}(C^*)\), and gives \((C^*,T^*)\) to \(\mathcal{A}\).
5. After the game, \(\mathcal{A}\) outputs a bit \(b'\). \(\mathcal{B}\) outputs the same bit as its guess for \(b\).

*Analysis:* The view of \(\mathcal{A}\) in the simulated game is *identical* to its view in the real EtM IND‑CPA game because the MAC key is fresh and the MAC is computed on the exact ciphertext the challenger would have produced. The MAC does not depend on the secret bit \(b\); it is a deterministic function of \(C\). Hence any advantage \(\mathcal{A}\) has translates directly to the same advantage for \(\mathcal{B}\). Therefore IND‑CPA of \(\Pi_E\) implies IND‑CPA of the EtM construction.

### 2. Integrity (INT‑CTXT) of \(\Pi_{EtM}\)
**Goal:** For any PPT forgery adversary \(\mathcal{A}\) against the INT‑CTXT game of \(\Pi_{EtM}\) we build a PPT forger \(\mathcal{F}\) against the EUF‑CMA game of \(\Pi_M\) such that
\[\mathrm{Adv}^{\text{INT‑CTXT}}_{\Pi_{EtM}}(\mathcal{A}) \le \mathrm{Adv}^{\text{EUF‑CMA}}_{\Pi_M}(\mathcal{F}).\]

*Construction of \(\mathcal{F}\):*
1. \(\mathcal{F}\) receives a MAC verification key \(K_M\) (or equivalently, a MAC signing oracle) from the EUF‑CMA game.
2. It generates its own encryption key \(K_E \leftarrow \mathsf{KGen}_E(1^\lambda)\).
3. It simulates the encryption oracle for \(\mathcal{A}\): on a query \((AD,M)\), compute \(C \gets \mathsf{Enc}_{K_E}(AD,M)\) and obtain the tag by querying its signing oracle: \(T \gets \mathsf{Tag}_{K_M}(C)\). Return \((C,T)\) to \(\mathcal{A}\).
4. After the query phase, \(\mathcal{A}\) outputs a purported forgery \((C^*,T^*)\).
5. \(\mathcal{F}\) outputs \((C^*,T^*)\) as its forgery attempt against the MAC scheme.

*Verification:* If \(\mathcal{A}\) succeeds in the INT‑CTXT game, then:
* \(C^*\) decrypts correctly (i.e., \(\mathsf{Dec}_{K_E}(AD,C^*) \neq \bot\)), and
* \(\mathsf{Vfy}_{K_M}(C^*,T^*) = 1\), and
* the pair \((C^*,T^*)\) was never given by the encryption oracle.

Because the MAC tags are computed **only** on the ciphertext, condition (2) means that \((C^*,T^*)\) is a *valid* MAC forgery on a message \(C^*\) that the forger has never queried to its signing oracle (the encryption oracle never returned the same ciphertext‑tag pair). Hence \(\mathcal{F}\) wins the EUF‑CMA game. The probability of this event is exactly the INT‑CTXT advantage of \(\mathcal{A}\).

Thus any successful integrity adversary against EtM yields a successful EUF‑CMA forger against the MAC.

### 3. Putting the two reductions together
If \(\Pi_E\) is IND‑CPA secure and \(\Pi_M\) is EUF‑CMA secure, then any PPT adversary \(\mathcal{A}\) against the combined scheme has negligible advantage in both the IND‑CPA and INT‑CTXT games. By definition, the EtM construction is a **generically secure AE scheme**.
---
## Security assumptions explicitly used
| Component | Assumption | Reason it is needed |
|-----------|------------|----------------------|
| Encryption \(\Pi_E\) | **IND‑CPA** (indistinguishability under chosen‑plaintext attacks) | Guarantees confidentiality of the ciphertexts; the MAC cannot leak information about the hidden bit because it only sees the ciphertext.
| MAC \(\Pi_M\) | **EUF‑CMA** (existential unforgeability under chosen‑message attack) | Guarantees that an adversary cannot produce a new valid tag on a ciphertext it has not seen, which is exactly the integrity requirement.
| Keys | **Independence** of \(K_E\) and \(K_M\) | Prevents cross‑influence; the reductions treat the two keys as separate random values.

No additional assumptions (e.g., CCA security of the encryption) are required because the MAC is verified **before** decryption, eliminating decryption‑oracles in the integrity game.
---
## Sketch of the hybrid argument (optional view)
An alternative presentation uses a **hybrid world** argument:
1. **Hybrid 0** – Real EtM scheme.
2. **Hybrid 1** – Replace the MAC tag with a *random* string of the same length (still checked by the verification algorithm). The adversary’s view is computationally indistinguishable because a successful distinguisher would break EUF‑CMA (a tag on a fresh message could be predicted). This hybrid already gives integrity.
3. **Hybrid 2** – Replace the encryption algorithm with a truly random permutation (or ideal cipher) while keeping the MAC unchanged. IND‑CPA of \(\Pi_E\) ensures indistinguishability between Hybrid 1 and Hybrid 2, yielding confidentiality.
Hybrid 2 is trivially secure, completing the proof.
---
## Conclusion
Under the standard assumptions that the underlying encryption scheme is IND‑CPA secure and the MAC is EUF‑CMA secure, the Encrypt‑then‑MAC construction satisfies both IND‑CPA and INT‑CTXT security for any instantiation of the components.  Consequently, EtM is *generically secure* as an authenticated‑encryption scheme.
