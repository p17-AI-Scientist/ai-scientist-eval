# Problem 2 – Question D (6 points)

## Sketch proof that **Encrypt‑then‑Mac (EtM)** is generically secure as an Authenticated‑Encryption (AE) scheme

We consider the following black‑box composition of two symmetric primitives:

* **Encryption scheme** \(\mathcal{E}= (\mathsf{KGen}_E,\; \mathsf{Enc},\; \mathsf{Dec})\) that is **IND‑CPA secure**.
* **MAC scheme** \(\mathcal{M}= (\mathsf{KGen}_M,\; \mathsf{Tag},\; \mathsf{Vfy})\) that is **strongly unforgeable under chosen‑message attacks (SUF‑CMA)**.

Both keys are generated independently (or from a KDF) and the two algorithms are accessed as black‑boxes.

---

### EtM construction

*Key generation*:
```
(k_E , k_M) ← (KGen_E(1^λ), KGen_M(1^λ)).
```

*Encryption* (AE‑Enc):
```
c ← Enc_{k_E}(m)                // ciphertext (includes any nonce/IV)
t ← Tag_{k_M}(c)                // MAC of the ciphertext
return (c, t).
```

*Decryption* (AE‑Dec):
```
if Vfy_{k_M}(c, t) = ⊥ then
    return ⊥                     // integrity failure
m ← Dec_{k_E}(c)
return m.
```
The MAC is checked **before** any decryption takes place.

---

## Goal
Show that the above construction satisfies **both**:
1. **IND‑CPA** (confidentiality) for the AE scheme.
2. **INT‑CTXT** (integrity of ciphertexts) for the AE scheme.

In other words, for every PPT adversary \(\mathcal{A}\) the advantages
\[\operatorname{Adv}^{\text{ind‑cpa}}_{\text{EtM}}(\mathcal{A})\quad\text{and}\quad\operatorname{Adv}^{\text{int‑ctxt}}_{\text{EtM}}(\mathcal{A})\]
are negligible in the security parameter \(\lambda\).

The proof proceeds by reductions to the IND‑CPA security of \(\mathcal{E}\) and the SUF‑CMA security of \(\mathcal{M}\).

---

## 1. Confidentiality (IND‑CPA) reduction

### Claim
If \(\mathcal{E}\) is IND‑CPA secure, then the EtM construction is IND‑CPA secure, regardless of the MAC.

### Proof sketch
Consider an IND‑CPA adversary \(\mathcal{A}\) against the EtM scheme. We build a simulator \(\mathcal{B}\) that attacks the IND‑CPA game of \(\mathcal{E}\).

* \(\mathcal{B}\) receives a challenge ciphertext \(c^{*}\) from the IND‑CPA challenger for \(\mathcal{E}\).  It does not know the underlying key \(k_E\), but it can query the encryption oracle for any plaintexts of its choice.
* \(\mathcal{B}\) generates its own MAC key \(k_M \leftarrow KGen_M\).  When the EtM challenger (simulated for \(\mathcal{A}\)) asks for an encryption of a message \(m\), \(\mathcal{B}\) forwards \(m\) to its own IND‑CPA encryption oracle, obtains a ciphertext \(c\), computes \(t = Tag_{k_M}(c)\), and returns \((c,t)\) to \(\mathcal{A}\).
* For the *challenge* query of \(\mathcal{A}\) (two equal‑length messages \(m_0,m_1\)), \(\mathcal{B}\) forwards \(m_b\) (where \(b\) is the hidden bit in the IND‑CPA game) to its challenger and receives the challenge ciphertext \(c^{*}\).  It then computes \(t^{*}=Tag_{k_M}(c^{*})\) and sends \((c^{*},t^{*})\) to \(\mathcal{A}\).
* Finally, \(\mathcal{A}\) outputs a guess \(b'\); \(\mathcal{B}\) outputs the same guess as its own IND‑CPA guess.

Because the MAC tag is a deterministic function of the ciphertext and is computed with a key unknown to the IND‑CPA challenger, the view of \(\mathcal{A}\) is *exactly* the EtM view.  Therefore, the advantage of \(\mathcal{A}\) in distinguishing the EtM ciphertexts is identical to the advantage of \(\mathcal{B}\) in the IND‑CPA game for \(\mathcal{E}\).  Consequently, if \(\mathcal{E}\) is IND‑CPA secure, the EtM construction inherits negligible advantage.
∎

---

## 2. Integrity (INT‑CTXT) reduction

### Claim
If \(\mathcal{M}\) is strongly unforgeable (SUF‑CMA) then the EtM construction satisfies INT‑CTXT security, regardless of the encryption scheme.

### Proof sketch
Assume a PPT adversary \(\mathcal{A}\) that wins the INT‑CTXT game against EtM with non‑negligible probability \(ε\).  We construct a forger \(\mathcal{F}\) that breaks the SUF‑CMA security of \(\mathcal{M}\).

* \(\mathcal{F}\) receives a MAC key generation challenge: it obtains a MAC verification key \(vk_M\) (or equivalently the secret MAC key \(k_M\) depending on the formulation) and an *oracle* \(\mathsf{Tag}_{k_M}(·)\) that it can query on any message.
* \(\mathcal{F}\) generates its own encryption key pair \((k_E,\cdot)\) by running \(KGen_E\).  It now simulates the EtM environment for \(\mathcal{A}\):
  * When \(\mathcal{A}\) asks for an encryption of a plaintext \(m\), \(\mathcal{F}\) computes \(c = Enc_{k_E}(m)\) using its own encryption key, queries the MAC oracle to obtain \(t = Tag_{k_M}(c)\), and returns \((c,t)\) to \(\mathcal{A}\).
* After any number of such queries, \(\mathcal{A}\) outputs a *fresh* ciphertext‑tag pair \((c^{*},t^{*})\) that it claims will be accepted by the EtM decryption algorithm, i.e., \(Vfy_{k_M}(c^{*},t^{*}) = 1\) and \(c^{*}\) was never returned by the encryption oracle.
* \(\mathcal{F}\) now outputs \((c^{*},t^{*})\) as its forgery against the MAC scheme.

Why is this a valid MAC forgery?
* By construction, \(t^{*}\) is a valid tag for \(c^{*}\) under \(k_M\) (the verification succeeded).
* The pair \((c^{*},t^{*})\) is *fresh* with respect to the MAC oracle because the only MAC tags \(\mathcal{F}\) ever received were on ciphertexts that were produced by its own encryption oracle.  Since \(c^{*}\) was never output by the encryption oracle, the MAC oracle has never been queried on \(c^{*}\).
* Hence \((c^{*},t^{*})\) is a successful existential forgery against the MAC scheme.

The reduction is tight: the success probability of \(\mathcal{F}\) is exactly the success probability \(ε\) of \(\mathcal{A}\).  Therefore, if \(\mathcal{M}\) is SUF‑CMA secure, \(ε\) must be negligible, establishing INT‑CTXT security for EtM.
∎

---

## 3. Combined AE security

From the two reductions we obtain:
* **Confidentiality** holds under the assumption that \(\mathcal{E}\) is IND‑CPA secure.
* **Integrity** holds under the assumption that \(\mathcal{M}\) is SUF‑CMA secure.
* The reductions are *black‑box*: they use the primitives only via their public APIs (encryption, MAC, verification) and do not rely on any special structure of the schemes.

Hence the **Encrypt‑then‑Mac composition is *generically* secure**: *any* IND‑CPA encryption scheme combined with *any* strongly unforgeable MAC yields an AE scheme that is IND‑CPA + INT‑CTXT secure.

---

## 4. Security assumptions restated
| Component | Required property | Formal notation |
|-----------|-------------------|-----------------|
| Encryption \(\mathcal{E}\) | IND‑CPA security | \(\forall\,\mathcal{A}_{\text{IND‑CPA}}:\,\operatorname{Adv}^{\text{ind‑cpa}}_{\mathcal{E}}(\mathcal{A}) \le \text{negl}(\lambda)\) |
| MAC \(\mathcal{M}\) | Strong unforgeability (SUF‑CMA) | \(\forall\,\mathcal{F}_{\text{SUF}}:\,\operatorname{Adv}^{\text{suﬀ‑cma}}_{\mathcal{M}}(\mathcal{F}) \le \text{negl}(\lambda)\) |

No additional assumptions (e.g., non‑malleability of the encryption) are needed, which distinguishes EtM from the MtE and E\&M compositions.

---

### Closing remark
The above sketch follows the standard proof pattern found in modern cryptography textbooks (e.g., Bellare–Rogaway 2004, Rogaway 2010).  It demonstrates that **Encrypt‑then‑Mac** enjoys *generic* AE security: the security of the whole scheme reduces directly to the well‑studied security notions of its constituent encryption and MAC primitives.

---

*All reasoning is done under the standard PPT adversary model with negligible‑advantage definitions.*