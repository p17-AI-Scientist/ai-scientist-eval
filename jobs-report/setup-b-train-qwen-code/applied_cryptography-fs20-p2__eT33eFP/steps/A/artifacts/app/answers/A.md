# Problem 2 – Authenticated Encryption

## Question A (4 pts)

### IND‑CPA security (indistinguishability under chosen‑plaintext attack)

An authenticated‑encryption (AE) scheme is a pair of PPT algorithms \(\mathsf{Gen},\mathsf{Enc},\mathsf{Dec}\).  For IND‑CPA we consider the following **game** between a challenger \(\mathcal{C}\) and an adversary \(\mathcal{A}\):

1. **Key generation.**  \(k \gets \mathsf{Gen}(1^\lambda)\) where \(\lambda\) is the security parameter.
2. **Phase 1 – encryption queries.**  \(\mathcal{A}\) may adaptively issue any number of encryption queries
   \(m\in \mathcal{M}\) and receives the corresponding ciphertexts \(c = \mathsf{Enc}_k(m)\).
3. **Challenge.**  \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1\).
   The challenger flips a fair coin \(b\in\{0,1\}\) and returns the *challenge ciphertext*
   \(c^* = \mathsf{Enc}_k(m_b)\).
4. **Phase 2 – encryption queries.**  \(\mathcal{A}\) may continue to request encryptions of any
   messages **except** the challenge pair (the usual *no‑replay* restriction).
5. **Guess.**  \(\mathcal{A}\) outputs a bit \(b'\).  It wins if \(b'=b\).

The **advantage** of \(\mathcal{A}\) in the IND‑CPA experiment is
\[
    \mathrm{Adv}^{\text{IND‑CPA}}_{\Pi}(\mathcal{A}) = \big|\Pr[ b' = b ] - 1/2 \big|.
\]
The scheme \(\Pi\) is *IND‑CPA secure* if for every probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) running in time \(t\) and making at most \(q\) encryption queries, the advantage is negligible in the security parameter \(\lambda\):
\[
    \mathrm{Adv}^{\text{IND‑CPA}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(\lambda).
\]
In words: no efficient adversary with polynomial resources can distinguish encryptions of two chosen messages with probability noticeably better than random guessing.

---

### INT‑CTXT security (integrity of ciphertexts)

Integrity (also called *ciphertext authenticity*) requires that an adversary cannot produce a fresh ciphertext that decrypts to a valid plaintext without having asked for it.

The **INT‑CTXT game** proceeds as follows:

1. **Key generation.**  \(k \gets \mathsf{Gen}(1^\lambda)\).
2. **Encryption oracle.**  The adversary \(\mathcal{A}\) may make any number of encryption queries
   \(m \in \mathcal{M}\) and receives \(c = \mathsf{Enc}_k(m)\).
3. **Forgery attempt.**  After the queries, \(\mathcal{A}\) outputs a ciphertext \(c^*\).
   The adversary wins if:
   * \(c^*\) was **not** returned by the encryption oracle (i.e., it is *fresh*), and
   * \(\mathsf{Dec}_k(c^*) \neq \perp\) (the decryption algorithm does **not** reject it).

The **advantage** of \(\mathcal{A}\) in the INT‑CTXT experiment is simply the probability that it wins:
\[
    \mathrm{Adv}^{\text{INT‑CTXT}}_{\Pi}(\mathcal{A}) = \Pr[ \mathcal{A} \text{ wins } ].
\]
A scheme is *INT‑CTXT secure* if for every PPT adversary \(\mathcal{A}\) running in time \(t\) with at most \(q\) encryption queries, the advantage is negligible:
\[
    \mathrm{Adv}^{\text{INT‑CTXT}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(\lambda).
\]
Intuitively, no efficient adversary can forge a new ciphertext that the receiver accepts as authentic.

---

### Authenticated‑encryption security

An AE scheme \(\Pi\) is *secure* if it simultaneously satisfies both notions:
* \(\Pi\) is **IND‑CPA secure** (confidentiality), **and**
* \(\Pi\) is **INT‑CTXT secure** (integrity).
Formally, for any PPT adversary \(\mathcal{A}\) that may use the same resources \((t,q)\) in the two experiments, we require
\[
    \mathrm{Adv}^{\text{IND‑CPA}}_{\Pi}(\mathcal{A}) + \mathrm{Adv}^{\text{INT‑CTXT}}_{\Pi}(\mathcal{A})\;\text{is negligible in }\lambda.
\]
Thus an adversary with polynomial time and a polynomial number of oracle queries cannot either distinguish encryptions of chosen messages or forge a valid ciphertext.  This combined guarantee defines the standard notion of **authenticated encryption**.

---

#### Remarks on resource bounds
* **Time** – The adversary runs in time polynomial in \(\lambda\).
* **Queries** – The number of encryption oracle calls \(q\) is polynomial in \(\lambda\).
* **Advantage** – *Negligible* means a function \(\nu(\lambda)\) such that for every positive polynomial \(p\) there exists \(\lambda_0\) with \(\nu(\lambda) < 1/p(\lambda)\) for all \(\lambda > \lambda_0\).

Under these bounds, an AE scheme meeting both definitions is considered secure.
