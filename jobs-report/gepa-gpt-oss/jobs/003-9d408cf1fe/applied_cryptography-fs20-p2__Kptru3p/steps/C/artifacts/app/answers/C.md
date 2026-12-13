# Problem 2 – Question C

**Why the Encrypt‑and‑Mac (E&M) composition is *not* generically secure**

---

## 1. What is meant by *generic security*?

In the context of composing a **symmetric encryption scheme** \(\mathcal{E}= (\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) and a **MAC scheme** \(\mathcal{M}= (\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\), a construction is said to be *generically secure* when the following holds:

> **For *any* encryption scheme that satisfies IND‑CPA security and *any* MAC that satisfies strong unforgeability, the resulting composed scheme is an **authenticated‑encryption (AE)** scheme (i.e., it achieves both IND‑CPA confidentiality and INT‑CTXT integrity).**

In other words, the security proof must rely *only* on the standard IND‑CPA guarantee of the encryption primitive and the unforgeability guarantee of the MAC primitive. No additional structural properties of the encryption algorithm (such as ciphertext injectivity, integrity, or binding) may be assumed. This is the notion used when we talk about “generic” composition: the construction works *universally* for all admissible underlying primitives.

---

## 2. Why E&M fails to obtain generic security

### 2.1. The E&M construction

```
Key generation:   k_E ← KGen_E , k_M ← KGen_M
Encryption(m):   c ← Enc_{k_E}(m)
                 t ← Tag_{k_M}(m)
                 output (c , t)
Decryption(c , t): m ← Dec_{k_E}(c)
                   if Vfy_{k_M}(m, t) = 1 then return m
                   else return ⊥
```

The MAC authenticates the **plaintext** \(m\) *after* decryption, while the ciphertext \(c\) is produced independently of the tag.  Consequently the tag does **not** bind the ciphertext to the plaintext.

### 2.2. Generic attack exploiting lack of binding

Assume only the minimal guarantees required for a *generic* proof:
* \(\mathcal{E}\) is IND‑CPA secure – it may still be **many‑to‑one**, i.e., there can exist distinct ciphertexts \(c\neq c'\) such that \(\mathsf{Dec}_{k_E}(c)=\mathsf{Dec}_{k_E}(c')=m\).  IND‑CPA does **not** forbid this; it only requires that an adversary cannot distinguish encryptions of chosen messages.
* \(\mathcal{M}\) is strongly unforgeable – the adversary cannot produce a fresh tag for a new message, but it may reuse a tag that it has already seen.

Given these assumptions, an adversary \(\mathcal{A}\) can win the INT‑CTXT game against E&M as follows:

1. **Learning phase** – Query the encryption oracle on a chosen plaintext \(m\).  The oracle returns a pair \((c, t)\) where
   * \(c = \mathsf{Enc}_{k_E}(m)\)
   * \(t = \mathsf{Tag}_{k_M}(m)\).
2. **Find a second ciphertext** – Because the encryption scheme may be many‑to‑one, there exists (by the pigeon‑hole principle) another distinct ciphertext \(c' \neq c\) with the same decryption result, i.e. \(\mathsf{Dec}_{k_E}(c') = m\).  The adversary can obtain such a \(c'\) in several ways:
   * **Brute‑force search**: Try random strings until a collision is found.  For a generic proof we only need *existence*; the search may be exponential, but the definition of generic security requires that the construction remain secure *without* assuming the search is infeasible.
   * **Structural knowledge**: For many concrete IND‑CPA schemes (e.g., a deterministic encryption that pads messages to a fixed length), collisions are trivial to produce.
3. **Forge** – Output the pair \((c', t)\) as a *new* ciphertext‑tag pair.  This pair was never produced by the encryption oracle because the ciphertext component is fresh.
4. **Verification** – The decryption algorithm first recovers \(m\) from \(c'\) and then checks the tag:
   \[ \mathsf{Vfy}_{k_M}(m, t) = 1, \]
   because \(t\) is a valid tag for \(m\).  Hence the adversary’s forgery is accepted, and the INT‑CTXT game is won.

The attack succeeds **without** breaking the MAC (the tag is reused, which is allowed) and **without** breaking the IND‑CPA property of the encryption scheme (the adversary never distinguishes two encryptions of chosen messages).  The only property that is violated is the *binding* between ciphertext and tag, which E&M does not provide.

### 2.3. Formal statement of failure

Let \(\mathsf{Forge}_{\mathcal{A}}^{\text{INT‑CTXT}}\) denote the event that \(\mathcal{A}\) wins the integrity‑of‑ciphertexts game against the E&M construction.
If the underlying encryption scheme admits two distinct ciphertexts \(c\neq c'\) with the same decryption, then for the adversary described above:
\[
\Pr[\mathsf{Forge}_{\mathcal{A}}^{\text{INT‑CTXT}}] \ge \Pr[\text{find such }c'] > 0,
\]
which is **non‑negligible** for many concrete schemes (e.g., deterministic encryption, or any scheme where the ciphertext space is smaller than the message space).  Hence the advantage is not bounded by a negligible function, contradicting the requirement for generic AE security.

Because the attack does **not** rely on any special weakness of the MAC—only on the fact that the MAC authenticates the plaintext and not the ciphertext—it applies to *any* strongly unforgeable MAC.  Likewise it applies to *any* IND‑CPA encryption, even those that are perfectly IND‑CPA secure, as long as they are not injective.  Therefore the E&M composition cannot be proved generically secure.

---

## 3. Summary

* **Generic security** = security that holds for *all* IND‑CPA encryptions and *all* strongly unforgeable MACs, without extra assumptions.
* **E&M** fails this notion because the MAC does not bind the ciphertext to the plaintext.  An adversary can exploit any encryption scheme that is many‑to‑one (a property not ruled out by IND‑CPA) to produce a fresh ciphertext that still verifies with an already‑known tag, breaking INT‑CTXT.
* Consequently, E&M is not a universally safe way to obtain authenticated encryption; the preferred generic composition is **Encrypt‑then‑Mac (EtM)**, which authenticates the ciphertext itself and thus resists the above attack.

---

*End of answer.*