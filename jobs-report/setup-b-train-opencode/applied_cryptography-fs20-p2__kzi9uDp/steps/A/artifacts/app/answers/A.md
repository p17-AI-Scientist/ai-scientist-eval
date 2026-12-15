# Problem 2 – Question A

## Authenticated Encryption (AE)
An **AE scheme** consists of three probabilistic‑polynomial‑time (PPT) algorithms:
- `KeyGen(1^λ) → k` (key generation)
- `Enc_k(m) → c` (encryption, may be randomized)
- `Dec_k(c) → m` or `⊥` (decryption, returns a special failure symbol `⊥`).

Security of an AE scheme is defined as the conjunction of two notions:
1. **Indistinguishability under chosen‑plaintext attack (IND‑CPA)**
2. **Integrity of ciphertexts (INT‑CTXT)**

Both notions are expressed as games between a challenger and a probabilistic polynomial‑time (PPT) adversary \(𝔄\).  The *advantage* of the adversary is the probability that it wins the game, minus the probability of a trivial random‑guess strategy.  An AE scheme is **secure** if for every PPT adversary that runs in time \(t\) and makes at most \(q\) oracle queries, the advantage in each game is *negligible* in the security parameter \(λ\).

---

## 1. IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)

### Game description
```
Game IND‑CPA(𝔈, λ):
    1. k ← KeyGen(1^λ)
    2. 𝔄 is given access to an encryption oracle Enc_k(·).
    3. 𝔄 may adaptively query Enc_k on any messages of its choice.
    4. 𝔄 outputs two equal‑length messages m0, m1.
    5. b ← {0,1} is chosen uniformly at random.
    6. c* ← Enc_k(m_b) is given to 𝔄.
    7. 𝔄 may continue to query Enc_k.
    8. 𝔄 finally outputs a bit \hat b.
    9. The game outputs 1 iff \hat b = b.
```
A standard left‑right diagram:
```
   Challenger                     Adversary
   ----------                     ---------
   k ← KeyGen                      
   ↔  Enc_k(·)  ◀─ oracle queries ─▶
   m0,m1  ──►
   b ← {0,1}
   c* = Enc_k(m_b) ──►   (challenge ciphertext)
   ◀─ \hat b (guess) ──
```
### Advantage
The IND‑CPA advantage of \(𝔄\) is
\[
Adv^{ind\_cpa}_{𝔈}(𝔄) = \big| Pr[𝔄
wins] - 1/2 \big|.
\]
A scheme is IND‑CPA secure if for every PPT adversary \(𝔄\) running in time \(t\) and making at most \(q\) encryption queries we have
\(Adv^{ind\_cpa}_{𝔈}(𝔄) \leq negl(λ)\).

---

## 2. INT‑CTXT (Integrity of Ciphertexts)

### Game description
```
Game INT‑CTXT(𝔈, λ):
    1. k ← KeyGen(1^λ)
    2. 𝔄 receives an encryption oracle Enc_k(·).
    3. 𝔄 may make any number of encryption queries, receiving ciphertexts.
    4. Eventually 𝔄 outputs a ciphertext c*.
    5. If c* was previously returned by the encryption oracle, the game aborts (the output is ignored).
    6. Otherwise the challenger computes m* ← Dec_k(c*).
    7. The game outputs 1 iff m* \neq ⊥ (i.e., the ciphertext decrypts to a valid plaintext).
```
A diagram of the forgery game:
```
   Challenger                     Adversary
   ----------                     ---------
   k ← KeyGen                      
   ↔  Enc_k(·)  ◀─ queries ─▶
   (ciphertexts returned)          
   ◀─ c* (forgery) ──
   Dec_k(c*) → m* ?
   └─ 1 iff m* ≠ ⊥
```
### Advantage
The INT‑CTXT advantage of \(𝔄\) is simply the win probability:
\[
Adv^{int\_ctxt}_{𝔈}(𝔄) = Pr[𝔄
wins].
\]
The scheme has ciphertext integrity if for every PPT adversary \(𝔄\) with time \(t\) and at most \(q\) encryption queries we have
\(Adv^{int\_ctxt}_{𝔈}(𝔄) \leq negl(λ)\).

---

## 3. Authenticated‑Encryption security
An AE scheme \(𝔈\) is considered **secure** when it satisfies both notions simultaneously:
- it is IND‑CPA secure, and
- it is INT‑CTXT secure.
Formally, for every PPT adversary \(𝔄\) that runs in polynomial time and makes a polynomial number of queries, both
\(Adv^{ind\_cpa}_{𝔈}(𝔄)\) and \(Adv^{int\_ctxt}_{\𝔈}(𝔄)\) are negligible functions of the security parameter \(λ\).
In other words, no efficient adversary can distinguish encryptions of chosen messages nor can it produce a fresh ciphertext that decrypts to a valid plaintext.
