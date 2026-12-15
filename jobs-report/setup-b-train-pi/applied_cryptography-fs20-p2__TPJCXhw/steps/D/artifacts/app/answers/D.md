# Problem 2 – Authenticated Encryption

## Question D – Sketch proof that **Encrypt‑then‑Mac (EtM)** is generically secure

We prove that the EtM composition of an arbitrary symmetric‑encryption scheme

* \(\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})\) that is **IND‑CPA** secure, and
* a MAC scheme \(\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})\) that is **UF‑CMA** (unforgeable under chosen‑message attack)

yields an **authenticated‑encryption (AE)** scheme \(\Pi_{EtM}\) that satisfies both IND‑CPA and INT‑CTXT with only negligible loss.  The proof is a standard hybrid‑argument that treats the two security notions independently.

---
### 1. Definition of the EtM construction

```
Key generation:
    (k_E , k_M) ← (KGen_E(), KGen_M())
Encryption of m:
    c   ← Enc_{k_E}(m)                // probabilistic ciphertext (may contain IV/nonce)
    τ   ← Tag_{k_M}(c)                // MAC on the *ciphertext* only
    output (c , τ)
Decryption of (c , τ):
    if Vfy_{k_M}(c, τ) = false then return ⊥   // reject before any decryption
    m   ← Dec_{k_E}(c)
    return m
```
The MAC authenticates *exactly* the ciphertext that the encryption algorithm outputs; no plaintext is ever exposed to the MAC.

---
### 2. Security assumptions used

| Primitive | Assumption | Formal statement |
|-----------|------------|-----------------|
| \(\Pi_E\) | IND‑CPA   | For every PPT adversary \(\mathcal{A}\), \(\mathrm{Adv}^{IND‑CPA}_{\Pi_E}(\mathcal{A},\lambda) \le \text{negl}(\lambda)\). |
| \(\Pi_M\) | UF‑CMA   | For every PPT adversary \(\mathcal{F}\) that can query \(\mathsf{Tag}_{k_M}(·)\), \(\mathrm{Adv}^{UF‑CMA}_{\Pi_M}(\mathcal{F},\lambda) \le \text{negl}(\lambda)\). |

No further structure of the primitives (e.g., non‑malleability, strong unforgeability) is required; the proof treats them as black boxes.

---
### 3. IND‑CPA security of \(\Pi_{EtM}\)

We consider the standard IND‑CPA game for the AE scheme.  The challenger generates \((k_E,k_M)\) and gives the adversary access to a **left‑or‑right encryption oracle**:

```
Enc^{LR}_{k_E,k_M}(m0,m1):
    if |m0| ≠ |m1| abort
    c   ← Enc_{k_E}(m_b)   // b is the hidden challenge bit
    τ   ← Tag_{k_M}(c)
    return (c,τ)
```
The adversary outputs a guess \(b'\).

#### Hybrid argument

* **Game 0** – the real IND‑CPA game for \(\Pi_{EtM}\).
* **Game 1** – identical to Game 0 except that the MAC key \(k_M\) is *re‑generated* after the challenger has fixed the challenge bit \(b\). Because the MAC output is a deterministic function of \(c\) and \(k_M\), the distribution of \((c,τ)\) is unchanged; thus \(\Pr[Game0\,\text{wins}] = \Pr[Game1\,\text{wins}].
* **Game 2** – replace the MAC generation step with a *perfect* random tag that is independent of \(c\).  Formally, on each oracle call the challenger returns \((c,\tau_{rand})\) where \(\tau_{rand}\) is sampled uniformly from the tag space.  The only difference between Game 1 and Game 2 is the use of the real MAC versus a random function on inputs that are chosen adaptively by the adversary.
  By the UF‑CMA security of the MAC, an adversary that can distinguish Game 1 from Game 2 would be able to produce a valid tag on a *new* ciphertext, i.e. to forge the MAC.  Hence
  \[|\Pr[Game1\,\text{wins}] - \Pr[Game2\,\text{wins}]| \le \mathrm{Adv}^{UF‑CMA}_{\Pi_M}(\mathcal{B},\lambda)\]
  for some PPT forger \(\mathcal{B}\).
* **Game 3** – drop the MAC completely (i.e., the oracle simply returns the ciphertext \(c\)).  Since the random tag in Game 2 is independent of \(c\), the adversary's view in Game 2 is exactly the view of a standard IND‑CPA encryption oracle for \(\Pi_E\) together with an independent random string.  Consequently
  \[\Pr[Game2\,\text{wins}] = \Pr[\text{IND‑CPA game for }\Pi_E\text{ wins}].\]
  By IND‑CPA security of \(\Pi_E\) the advantage of any PPT adversary in distinguishing Game 3 (equivalently Game 2) is negligible.

Putting the hybrids together, for any IND‑CPA adversary \(\mathcal{A}\) against \(\Pi_{EtM}\) we obtain
\[
\mathrm{Adv}^{IND‑CPA}_{\Pi_{EtM}}(\mathcal{A},\lambda) \le
  \mathrm{Adv}^{IND‑CPA}_{\Pi_E}(\mathcal{A}',\lambda) +
  \mathrm{Adv}^{UF‑CMA}_{\Pi_M}(\mathcal{B},\lambda)\]
where \(\mathcal{A}'\) and \(\mathcal{B}\) are PPT reductions.  Both terms are negligible, therefore \(\Pi_{EtM}\) is IND‑CPA secure.

---
### 4. INT‑CTXT (ciphertext‑integrity) security of \(\Pi_{EtM}\)

The INT‑CTXT game gives the adversary an encryption oracle and then asks it to output a *fresh* ciphertext‑tag pair \((c^*,\tau^*)\) that is accepted by the decryption algorithm.

Suppose an adversary \(\mathcal{F}\) wins this game with non‑negligible probability \(\epsilon\).  By definition, the pair must be **fresh**, i.e. \((c^*,\tau^*)\) was never returned by the encryption oracle.

Observe the decryption algorithm of EtM:
1. It first checks \(\mathsf{Vfy}_{k_M}(c^*,\tau^*)\).  If the check fails, the algorithm returns \(\perp\) and never calls \(\mathsf{Dec}_{k_E}\).
2. Only if the MAC verification succeeds does the algorithm decrypt \(c^*\).

Hence any successful forgery forces the MAC verification to succeed on a ciphertext that the adversary has never seen authenticated before.  This is *exactly* a MAC forgery.  We can build a UF‑CMA forger \(\mathcal{B}\) as follows:

* \(\mathcal{B}\) receives a MAC key \(k_M\) and a tagging oracle \(\mathsf{Tag}_{k_M}(·)\).
* It runs the IND‑CPA encryption oracle of the AE game itself using the *real* encryption key \(k_E\) (which it generates itself via \(\mathsf{KGen}_E\)).
* For every encryption query on a message \(m\) it computes \(c ← \mathsf{Enc}_{k_E}(m)\) and obtains \(\tau ← \mathsf{Tag}_{k_M}(c)\) by forwarding \(c\) to its tagging oracle.  It returns \((c,\tau)\) to \(\mathcal{F}\).
* When \(\mathcal{F}\) finally outputs a fresh pair \((c^*,\tau^*)\), \(\mathcal{B}\) outputs \((c^*,\tau^*)\) as its own forgery attempt.

Because \((c^*,\tau^*)\) was never produced by the encryption oracle, the tag \(\tau^*\) was never obtained from the tagging oracle on input \(c^*\).  Therefore \(\mathcal{B}\) has produced a *valid* tag on a *new* message to the MAC – a UF‑CMA forgery.  The success probability of \(\mathcal{B}\) is exactly the success probability \(\epsilon\) of \(\mathcal{F}\).

Consequently,
\[\epsilon \le \mathrm{Adv}^{UF‑CMA}_{\Pi_M}(\mathcal{B},\lambda)\]
which is negligible by the MAC assumption.  Hence no PPT adversary can win the INT‑CTXT game with non‑negligible advantage, and \(\Pi_{EtM}\) has ciphertext integrity.

---
### 5. Putting the two parts together

We have shown:
* **Confidentiality:** IND‑CPA of \(\Pi_{EtM}\) reduces to IND‑CPA of the underlying encryption.
* **Integrity:** INT‑CTXT of \(\Pi_{EtM}\) reduces to UF‑CMA of the underlying MAC.
Both reductions are black‑box; they do not rely on any special algebraic properties of the primitives.

Therefore, **for any IND‑CPA symmetric‑encryption scheme and any UF‑CMA MAC, the Encrypt‑then‑Mac composition is an authenticated‑encryption scheme that is generically secure** (i.e., it satisfies the two defining security notions with only negligible loss).

---
### 6. Remark on the “generic’’ qualifier

The term *generic* means exactly the above: the security proof works for *any* pair of primitives satisfying the minimal standard notions.  No additional requirements such as non‑malleability of the encryption or strong unforgeability of the MAC are needed, unlike the MtE or E&M compositions.

---
**QED**
