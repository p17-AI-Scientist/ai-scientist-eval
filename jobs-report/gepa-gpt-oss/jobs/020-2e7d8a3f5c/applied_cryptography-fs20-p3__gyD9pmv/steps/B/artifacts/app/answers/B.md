# Problem 3 – Question B (4 points)

### IND‑CCA security for a public‑key encryption scheme

Let `Π = (KGen, Enc, Dec)` be a public‑key encryption (PKE) scheme with public‑key space `PK`, secret‑key space `SK`, message space `𝔐` and ciphertext space `ℂ`.  The **indistinguishability under chosen‑ciphertext attack (IND‑CCA)** notion is expressed through a game between a *challenger* `C` and an *adversary* `𝔄` that runs in at most `t` time.

---
#### IND‑CCA security game (single‑challenge)
1. **Key generation** – `C` runs `KGen(1^λ)` and obtains a key pair `(pk, sk)`.  It gives `pk` to `𝔄` and keeps `sk` secret.
2. **Decryption‑oracle phase (pre‑challenge)** – `𝔄` may adaptively query a *decryption oracle* `Dec(sk,·)` on any ciphertext `c` of its choice, **except** that it is not allowed to query the challenge ciphertext (which does not yet exist).  The oracle returns `Dec(sk,c)` (the plaintext or the failure symbol `⊥`).
3. **Challenge** – `𝔄` outputs two equal‑length messages `m₀ , m₁ ∈ 𝔐`.  The challenger samples a uniform random bit `b ← {0,1}` and computes the challenge ciphertext `c* ← Enc(pk, m_b)`.  It sends `c*` to `𝔄`.
4. **Decryption‑oracle phase (post‑challenge)** – `𝔄` continues to make decryption‑oracle queries, but it is **forbidden** to query `c*` itself (or any ciphertext that would trivially reveal `b`).  Each query is answered as in step 2.
5. **Guess** – Finally, `𝔄` outputs a guess `b' ∈ {0,1}`.  The adversary *wins* if `b' = b`.
---
The **advantage** of `𝔄` in this game is
\[
\mathrm{Adv}^{\mathrm{IND\mbox{-}CCA}}_{Π}(𝔄) \,=\, \big| \Pr[ b' = b ] - 1/2 \big|.
\]
All probabilities are taken over the randomness of `KGen`, the encryption algorithm (if randomized), the challenger’s choice of `b`, and any internal randomness of `𝔄`.

---
#### $(q_d, t, \epsilon)$‑security
A PKE scheme `Π` is said to be **$(q_d, t, \epsilon)$‑secure** under IND‑CCA if **every** probabilistic polynomial‑time adversary `𝔄` that
* runs in time at most `t`,
* makes at most `q_d` decryption‑oracle queries (the sum of queries in the pre‑ and post‑challenge phases),

satisfies
\[
\mathrm{Adv}^{\mathrm{IND\mbox{-}CCA}}_{Π}(𝔄) \le \epsilon.
\]
In other words, even an adversary given the ability to ask up to `q_d` decryption queries and limited to `t` computation cannot distinguish which of the two challenge messages was encrypted with probability noticeably better than random guessing, the advantage being bounded by the negligible parameter `ε`.

---
### Why IND‑CCA matters in practice
1. **Robustness against malleability and adaptive attacks** – In many real‑world protocols an attacker can obtain decryptions of ciphertexts that are related to the challenge ciphertext (e.g., by intercepting traffic, modifying it, and forcing a victim to decrypt).  IND‑CCA guarantees that such adaptive decryption queries do not help the attacker learn any information about the underlying plaintext.
2. **Composition safety** – Cryptographic protocols often reuse encryption primitives inside larger constructions (e.g., hybrid encryption, key‑exchange, signatures).  IND‑CCA is a *strong* notion that remains secure under composition; a scheme that is only IND‑CPA secure may become vulnerable when combined with other operations that effectively provide a decryption oracle.
3. **Real‑world attacks** – Historical attacks on textbook RSA (Bleichenbacher’s padding oracle, “ROCA”, etc.) exploited the ability of an attacker to query a decryption service.  Schemes that are proven IND‑CCA (e.g., RSA‑OAEP with proper proof, Goldwasser‑Micali, Cramer‑Shoup) are designed precisely to thwart such attacks.
4. **Regulatory and standards compliance** – Modern standards (e.g., NIST’s RSA‑OAEP, PKCS#1 v2.2, TLS 1.3) require CCA‑secure encryption primitives because they provide the strongest guarantee that a ciphertext leaks no information even when an adversary can interact with a decryption oracle.

Hence, IND‑CCA security is the de‑facto baseline for any public‑key encryption that is intended for deployment in hostile environments where adaptive chosen‑ciphertext attacks are realistic.
