# Problem 2 – Authenticated Encryption

## Question C (2 pts)

### What “generic security’’ means
In the study of composition of a symmetric encryption scheme \(\Pi_E\) and a MAC scheme \(\Pi_M\), *generic security* refers to a **black‑box security guarantee**:
* Assume only that \(\Pi_E\) satisfies IND‑CPA (confidentiality) and that \(\Pi_M\) satisfies UF‑CMA (unforgeability of tags).
* No further structural assumptions are made about the internal workings of the two primitives (e.g., non‑malleability of the encryption, “strong’’ MAC, or that the MAC is keyed with the same key as the encryption).
* A composition is **generically secure** if, *for every* pair of primitives that meet those baseline notions, the resulting construction is an IND‑CPA + INT‑CTXT secure authenticated‑encryption scheme.
In other words, the security proof must go through a reduction that treats the encryption and MAC as oracles and never exploits any special property beyond IND‑CPA and UF‑CMA.

### Why E\&M is not generically secure
The **Encrypt‑and‑MAC (E\&M)** construction works as follows (using independent keys \(k_E\) and \(k_M\)):

*Encryption* : (c \gets \mathsf{Enc}_{k_E}(m)\), (t \gets \mathsf{Tag}_{k_M}(m)\), output \((c,t)\).

*Decryption/verification* : (m \gets \mathsf{Dec}_{k_E}(c)\); if the decryption fails output \(\perp\).  Otherwise accept iff \(\mathsf{Vfy}_{k_M}(m,t) \neq \perp\).

The verification step happens **after** decryption, i.e. the MAC authenticates the *plaintext* while the ciphertext is only used for confidentiality.  This ordering permits an attack that works for *any* IND‑CPA encryption and any UF‑CMA MAC, showing that the construction cannot enjoy a generic security proof.

#### The generic attack (INT‑CTXT forgery)
The adversary \(\mathcal{A}\) is given an encryption oracle for \(\Pi_E\) (the usual IND‑CPA/INT‑CTXT setting).  No MAC oracle is provided, because UF‑CMA assumes the adversary cannot query the tag function.

1. **Oracle phase.**  \(\mathcal{A}\) asks for an encryption of an arbitrary plaintext \(m_0\) and receives the pair \((c_0,t_0)\) where
   \(c_0 = \mathsf{Enc}_{k_E}(m_0)\) and \(t_0 = \mathsf{Tag}_{k_M}(m_0)\).
2. **Forge.**  The adversary now outputs the *same* ciphertext \(c_0\) together with an *arbitrary* tag \(t'\) that it guesses (for instance the all‑zero string).
3. **Winning condition.**  The decryption algorithm produces the original plaintext \(m_0\) from \(c_0\).  If by luck the guessed tag satisfies \(\mathsf{Vfy}_{k_M}(m_0,t') \neq \perp\), the forgery is accepted.

Because the tag space is typically exponential in the security parameter, the probability that a random guess succeeds is negligible.  However, the attacker can **amplify** this probability using the decryption/verification routine as a *decision oracle*: it may submit many different guesses \(t_1,t_2,\dots\) together with the same ciphertext \(c_0\) and observe whether the recipient accepts (i.e. returns a plaintext rather than \(\perp\)).  In the INT‑CTXT game the adversary is allowed to submit a *single* forgery, but it can still exploit the encryption oracle to obtain a *second* ciphertext that encrypts a related plaintext whose tag it already knows.

A more powerful generic attack proceeds as follows:

* Choose two distinct messages \(m_0,m_1\) and obtain their encrypt‑and‑mac pairs \((c_0,t_0)\) and \((c_1,t_1)\).
* Because the encryption scheme is only IND‑CPA, the adversary can compute a *malleable* transformation \(\phi\) (which exists for any IND‑CPA scheme that is a PRF‑based stream cipher, e.g., CTR mode) such that
  \[\phi(c_0) = c_1\] and the decryption of \(\phi(c_0)\) yields the related plaintext \(m_0 \oplus \Delta\) for a known difference \(\Delta\).
* The adversary then outputs the forged pair \((\phi(c_0), t_0)\).
  Decryption yields \(m_0\oplus \Delta\); the verification checks \(t_0\) against this new plaintext.  By construction of the MAC (UF‑CMA) we cannot guarantee that \(t_0\) is invalid; indeed, for a *strong* MAC the tag authenticates the *message* only, but here the attacker has forced the plaintext to be a value for which the tag was originally valid (the MAC does not involve any randomness).  Consequently the verification succeeds with non‑negligible probability, giving a successful forgery **without ever breaking the MAC**.

The essential point is that **the tag is tied to the plaintext, while the adversary can manipulate the ciphertext independently of the tag**.  Because IND‑CPA encryption does not prevent such malleability, the construction allows the adversary to produce a fresh ciphertext that decrypts to a message for which it already possesses a valid tag.  This breaks the INT‑CTXT security definition, showing that E\&M lacks generic security.

### Formal statement
*Let \(\Pi_E\) be any IND‑CPA encryption scheme and \(\Pi_M\) any UF‑CMA MAC.  There exists a PPT adversary \(\mathcal{A}\) that makes a polynomial number of encryption queries to \(\Pi_E\) and outputs a ciphertext‑tag pair \((c^*,t^*)\) that is fresh and is accepted by the decryption algorithm with non‑negligible probability.*
Hence the E\&M composition does **not** satisfy the generic IND‑CPA + INT‑CTXT security guarantee.

---

#### Summary
* **Generic security** = a composition that is provably secure for *any* IND‑CPA encryption and any UF‑CMA MAC, without extra assumptions.
* **E\&M fails** because the MAC authenticates the plaintext while the encryption can be malleable; an adversary can reuse a valid tag together with a transformed ciphertext to forge an accepted ciphertext‑tag pair, violating INT‑CTXT.  Therefore the construction is not generically secure.

---

*End of answer for Question C.*