# Problem 2 – Authenticated Encryption

## Question D (6 pts)

### Statement to be proved
Let \(\Pi_E = (\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) be a symmetric encryption scheme that is **IND‑CPA** secure and let \(\Pi_M = (\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\) be a MAC that is **UF‑CMA** (unforgeable under chosen‑message attack).  Define the **Encrypt‑then‑MAC (EtM)** composition \(\Pi_{EtM}\) as:

*Key generation* : \((k_E,k_M) \gets (\mathsf{KGen}_E(1^\lambda),\mathsf{KGen}_M(1^\lambda))\).

*Encryption* : given a plaintext \(m\), compute
\[c \gets \mathsf{Enc}_{k_E}(m),\qquad t \gets \mathsf{Tag}_{k_M}(c),\]
output the authenticated ciphertext \((c,t)\).

*Decryption* : given \((c',t')\), first verify the tag:
\[\text{if }\mathsf{Vfy}_{k_M}(c',t')=\perp\text{ then output }\perp;\]
otherwise output \(\mathsf{Dec}_{k_E}(c')\).

We must show that \(\Pi_{EtM}\) is **generically secure** as an AE scheme, i.e. it satisfies both IND‑CPA and INT‑CTXT security for **any** encryption scheme that is IND‑CPA and any MAC that is UF‑CMA, without further assumptions on their internal structure.

---

### Proof sketch – IND‑CPA security of EtM
We reduce an IND‑CPA adversary \(\mathcal{A}\) against \(\Pi_{EtM}\) to an IND‑CPA adversary \(\mathcal{B}\) against the underlying encryption \(\Pi_E\).

1. **Setup.**  \(\mathcal{B}\) receives a public‑key encryption challenge from its IND‑CPA challenger: it obtains a key \(k_E\) (or the ability to query an encryption oracle) and must distinguish whether a challenge ciphertext encrypts \(m_0\) or \(m_1\).
   \(\mathcal{B}\) also generates its own MAC key \(k_M \gets \mathsf{KGen}_M(1^\lambda)\).  It then gives \((k_E,k_M)\) to \(\mathcal{A}\) as the EtM key pair.
2. **Answering encryption queries.**  When \(\mathcal{A}\) asks for the encryption of a message \(m\), \(\mathcal{B}\) forwards \(m\) to its own encryption oracle and receives \(c = \mathsf{Enc}_{k_E}(m)\).  It computes the tag \(t = \mathsf{Tag}_{k_M}(c)\) (using its locally known MAC key) and returns \((c,t)\) to \(\mathcal{A}\).  This simulation is perfect because the distribution of \((c,t)\) is exactly that of the EtM scheme.
3. **Challenge phase.**  \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1\).  \(\mathcal{B}\) forwards them to its IND‑CPA challenger and receives the challenge ciphertext \(c^*\) which is an encryption of either \(m_0\) or \(m_1\).  \(\mathcal{B}\) computes \(t^* = \mathsf{Tag}_{k_M}(c^*)\) and gives \((c^*,t^*)\) to \(\mathcal{A}\).
4. **Guess.**  \(\mathcal{A}\) eventually outputs a bit \(b'\).  \(\mathcal{B}\) outputs the same bit as its own guess.

**Correctness of the reduction.**  The view of \(\mathcal{A}\) in the simulated game is *identical* to its view in the real EtM IND‑CPA experiment, because the only difference could be the origin of the tag, but \(\mathcal{B}\) used the genuine MAC key.  Consequently,\
\[\Pr[\mathcal{B}\text{ guesses }b]=\Pr[\mathcal{A}\text{ guesses }b].\]
Therefore the advantage of \(\mathcal{A}\) against EtM equals the advantage of \(\mathcal{B}\) against \(\Pi_E\):
\[\mathrm{Adv}^{\text{IND‑CPA}}_{EtM}(\mathcal{A}) = \mathrm{Adv}^{\text{IND‑CPA}}_{E}(\mathcal{B}).\]
Since \(\Pi_E\) is IND‑CPA secure, the latter advantage is negligible; hence the former is negligible.  Thus EtM inherits IND‑CPA security.

---

### Proof sketch – INT‑CTXT security of EtM
We now show that any adversary \(\mathcal{F}\) that forges a fresh ciphertext‑tag pair for EtM can be turned into a UF‑CMA forger \(\mathcal{G}\) against the MAC.

1. **Setup.**  \(\mathcal{G}\) receives a MAC key (or a Tag‑oracle) from its UF‑CMA challenger.  It also generates an encryption key \(k_E \gets \mathsf{KGen}_E(1^\lambda)\).  It gives the pair \((k_E,k_M)\) (where \(k_M\) is the secret MAC key provided implicitly by the challenger) to \(\mathcal{F}\).
2. **Encryption‑oracle simulation.**  When \(\mathcal{F}\) asks for the encryption of a message \(m\), \(\mathcal{G}\) computes \(c = \mathsf{Enc}_{k_E}(m)\) using its own encryption key, then asks the MAC challenger for a tag on the ciphertext: \(t = \mathsf{Tag}_{k_M}(c)\).  It returns the pair \((c,t)\) to \(\mathcal{F}\).
   Because the MAC challenger’s Tag oracle behaves exactly as the MAC’s Tag algorithm, this simulation is perfect.
3. **Forgery output.**  After making any number of queries, \(\mathcal{F}\) outputs a candidate pair \((c^*,t^*)\).
   By definition of INT‑CTXT, \(\mathcal{F}\) wins if:
   * \((c^*,t^*)\) was **not** among the pairs previously returned (freshness), and
   * \(\mathsf{Vfy}_{k_M}(c^*,t^*) \neq \perp\) (the tag verifies) and decryption of \(c^*\) does not abort.
4. **Constructing a MAC forgery.**  \(\mathcal{G}\) simply outputs \((c^*,t^*)\) as its own forgery to the UF‑CMA challenger.
   * Freshness is guaranteed because EtM’s encryption oracle never returned a tag for \(c^*\) — otherwise \((c^*,t^*)\) would not be fresh.
   * Verification succeeds by the assumption that \(\mathcal{F}\) won the INT‑CTXT game.
   Hence \(\mathcal{G}\) succeeds in forging a MAC tag for a new message \(c^*\).

**Reduction tightness.**  The probability that \(\mathcal{G}\) forges a MAC equals the probability that \(\mathcal{F}\) forges an EtM ciphertext:
\[\mathrm{Adv}^{\text{INT‑CTXT}}_{EtM}(\mathcal{F}) = \mathrm{Adv}^{\text{UF‑CMA}}_{M}(\mathcal{G}).\]
Since \(\Pi_M\) is UF‑CMA secure, the right‑hand side is negligible; therefore the left‑hand side is negligible, establishing INT‑CTXT security for EtM.

---

### Concluding argument for generic AE security
We have shown:
* **Confidentiality** – EtM is IND‑CPA secure assuming the underlying encryption is IND‑CPA.
* **Integrity** – EtM is INT‑CTXT secure assuming the underlying MAC is UF‑CMA.
Because the reductions use only black‑box access to the encryption and MAC oracles, **no additional structural assumptions** (e.g., non‑malleability, strong MAC, or synchronized keys) are required.  Thus the EtM construction is *generically secure*: for **any** pair of primitives meeting the listed baseline notions, the resulting scheme is an authenticated‑encryption scheme.

Formally, for any PPT adversary \(\mathcal{A}\) that runs in time \(t\) and makes at most \(q\) encryption queries against EtM,
\[
    \mathrm{Adv}^{\text{IND‑CPA}}_{EtM}(\mathcal{A}) + \mathrm{Adv}^{\text{INT‑CTXT}}_{EtM}(\mathcal{A})
    \leq \mathrm{Adv}^{\text{IND‑CPA}}_{E}(\mathcal{B}) + \mathrm{Adv}^{\text{UF‑CMA}}_{M}(\mathcal{G})
    \leq \mathsf{negl}(\lambda),
\]
where \(\mathcal{B}\) and \(\mathcal{G}\) run in comparable time and query bounds.  Hence \(\Pi_{EtM}\) satisfies the AE definition.

---

#### Assumptions used
* **Encryption** – IND‑CPA (indistinguishability under chosen‑plaintext attack).  No requirement of authenticity or non‑malleability.
* **MAC** – UF‑CMA (unforgeability under chosen‑message attack).  The MAC may be weak or strong; UF‑CMA suffices because the tag is over the ciphertext, which is under the adversary’s control only via the encryption oracle.
* **Key independence** – the encryption and MAC keys are generated independently.
* **Polynomial resources** – the adversary runs in PPT time and makes a polynomial number of encryption‑oracle queries.

Under these standard, black‑box assumptions, EtM is a *generic* authenticated‑encryption construction.

---

*End of answer for Question D.*