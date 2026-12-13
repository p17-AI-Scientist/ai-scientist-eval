# Problem 2 – Question D (6 points)

## Claim
The **Encrypt‑then‑MAC (EtM)** composition of a symmetric encryption scheme \(\Pi_E=(\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) and a MAC scheme \(\Pi_M=(\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\) is *generically* secure as an authenticated‑encryption (AE) scheme, **provided**:
1. \(\Pi_E\) is **IND‑CPA** secure.
2. \(\Pi_M\) is **strongly unforgeable under chosen‑message attacks (SUF‑CMA)**.
Under these assumptions any PPT adversary has only negligible advantage in both the IND‑CPA and the INT‑CTXT games against EtM.

---

## EtM construction (recap)
| Algorithm | Description |
|-----------|-------------|
| **KeyGen** | Sample \(k_E \gets \mathsf{KGen}_E(1^\lambda)\) and \(k_M \gets \mathsf{KGen}_M(1^\lambda)\). Output \(k=(k_E,k_M)\). |
| **Enc**\(_k(m)\) | Compute ciphertext \(c \gets \mathsf{Enc}_{k_E}(m)\). Compute MAC \(\tau \gets \mathsf{Tag}_{k_M}(c)\). Output \((c,\tau)\). |
| **Dec**\(_k(c,\tau)\) | Verify MAC: if \(\mathsf{Vfy}_{k_M}(c,\tau)=\bot\) output \(\bot\); otherwise return \(\mathsf{Dec}_{k_E}(c)\). |

The MAC authenticates exactly the data that will be decrypted, so any tampering is detected before decryption.

---

## Sketch proof of AE security
We treat the two AE requirements separately and then combine the bounds.

### 1. IND‑CPA security
Consider an IND‑CPA adversary \(\mathcal{A}\) against EtM. We construct an IND‑CPA adversary \(\mathcal{B}\) against the underlying encryption \(\Pi_E\).

**Hybrid 0 (real game).** The challenger generates \((k_E,k_M)\) and gives \(\mathcal{A}\) an encryption oracle returning \((c,\tau)\) where \(c=\mathsf{Enc}_{k_E}(\cdot)\) and \(\tau=\mathsf{Tag}_{k_M}(c)\).

**Hybrid 1.** Replace the MAC oracle by a *dummy* function that returns a uniformly random tag \(\tau\) of the correct length, independent of \(c\). Because the MAC key \(k_M\) is never used, the distribution of \((c,\tau)\) is unchanged except for the independent random tag. Since \(\tau\) is independent of the challenge bit, the adversary’s view is identical to Hybrid 0.

**Hybrid 2.** Remove the MAC completely and give \(\mathcal{A}\) only the ciphertext \(c\). The adversary’s advantage can change only by the probability that it distinguishes a real MAC tag from a random one. By the SUF‑CMA security of \(\Pi_M\) the tag is computationally indistinguishable from random; any distinguisher would constitute a MAC forgery with non‑negligible probability, contradicting SUF‑CMA. Hence the advantage difference between Hybrid 1 and Hybrid 2 is negligible.

Hybrid 2 is exactly the IND‑CPA game for the encryption scheme \(\Pi_E\). Therefore any non‑negligible advantage against EtM would give a non‑negligible advantage against \(\Pi_E\). By assumption \(\Pi_E\) is IND‑CPA, so the advantage of \(\mathcal{A}\) is negligible.

### 2. INT‑CTXT security
We now reduce an INT‑CTXT adversary \(\mathcal{A}\) for EtM to a MAC forger \(\mathcal{F}\).

In the INT‑CTXT game the adversary obtains ciphertext‑tag pairs \((c_i,\tau_i)\) from the encryption oracle and finally outputs a *fresh* pair \((c^*,\tau^*)\). The decryption algorithm first checks \(\mathsf{Vfy}_{k_M}(c^*,\tau^*)\); only if this verification succeeds does it decrypt.

If \(\mathcal{A}\) wins, it must have produced a fresh pair that passes verification, i.e. \(\mathsf{Vfy}_{k_M}(c^*,\tau^*)=\text{accept}\) while \((c^*,\tau^*)\) was never returned by the oracle. This is precisely a **MAC forgery** on a new message \(c^*\).

Construct \(\mathcal{F}\): simulate the EtM scheme for \(\mathcal{A}\) using its own MAC key (obtained from the MAC‑forge game). Whenever \(\mathcal{A}\) asks for encryption of a plaintext \(m\), \(\mathcal{F}\) encrypts it using the honest encryption key (which can be generated locally) to obtain \(c\) and then asks the MAC‑forge challenger for a tag on \(c\). It returns \((c,\tau)\) to \(\mathcal{A}\). When \(\mathcal{A}\) finally outputs \((c^*,\tau^*)\), \(\mathcal{F}\) forwards \((c^*,\tau^*)\) to the MAC‑forge challenger. If the challenger accepts, \(\mathcal{F}\) wins the MAC‑forge game.

Thus any successful INT‑CTXT attack yields a successful SUF‑CMA forgery. By the SUF‑CMA security of \(\Pi_M\) the advantage of \(\mathcal{A}\) is negligible.

### 3. Combination
The overall AE advantage of an adversary \(\mathcal{A}\) is the sum of its IND‑CPA and INT‑CTXT advantages. Both are bounded by negligible functions (the IND‑CPA advantage of \(\Pi_E\) and the SUF‑CMA advantage of \(\Pi_M\)). Hence the EtM construction is **generically AE secure**.

---

## Assumptions used
* **Encryption**: IND‑CPA security (confidentiality) against PPT adversaries.
* **MAC**: Strong unforgeability under chosen‑message attacks (SUF‑CMA). The MAC must be a deterministic, collision‑resistant tag function; the proof works for any MAC satisfying SUF‑CMA.
* The two keys are independent and generated uniformly at random.

Under these standard assumptions the EtM composition yields an authenticated‑encryption scheme that is secure for *any* concrete IND‑CPA encryption and any SUF‑CMA MAC, which is exactly the notion of *generic security*.
