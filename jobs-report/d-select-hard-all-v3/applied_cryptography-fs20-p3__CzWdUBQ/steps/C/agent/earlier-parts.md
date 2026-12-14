# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question A (4 points)

A public key encryption (PKE) scheme consists of a triple of algorithms (KGen, Enc, Dec). Describe the function of each of these algorithms and explain what is meant by the correctness of a PKE scheme.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 3 – Question A

**Public‑key encryption (PKE) scheme**

A PKE scheme is defined by three probabilistic polynomial‑time algorithms

1. **`KGen` (Key Generation)**
   - Input: a security parameter `λ` (usually the length of the modulus).
   - Output: a *public key* `pk` and a *secret (private) key* `sk`.
   - For RSA, `KGen` samples two large primes `p` and `q`, computes `n = p·q`, selects a public exponent `e` coprime to `φ(n) = (p‑1)(q‑1)`, and computes the private exponent `d ≡ e^{‑1} (mod φ(n))`. The public key is `pk = (n, e)` and the secret key is `sk = (n, d)` (the primes may also be kept as part of `sk`).

2. **`Enc` (Encryption)**
   - Input: a public key `pk` and a message `m` from the message space `𝔐` (for RSA, `m ∈ ℤ_n` and typically `0 ≤ m < n`).
   - Output: a ciphertext `c`.
   - Procedure (RSA): choose a random padding or random value `r` (if using a randomized padding scheme such as OAEP), then compute `c = m^e mod n` (or `c = Enc_{OAEP}(pk, m)`). The randomness ensures that encrypting the same `m` twice yields different ciphertexts.

3. **`Dec` (Decryption)**
   - Input: a secret key `sk` and a ciphertext `c`.
   - Output: a recovered message `m` (or a special failure symbol `⊥`).
   - Procedure (RSA): compute `m = c^d mod n` (or undo the padding transformation). If the ciphertext is malformed the algorithm may output `⊥`.

---

### Correctness of a PKE scheme

Correctness is the guarantee that decryption inverts encryption for every honestly generated key pair and every admissible plaintext. Formally, for all security parameters `λ` and for all key pairs `(pk, sk)` output by `KGen(λ)`, the following holds with overwhelming probability (over the randomness of `Enc` and any internal randomness of `KGen`):

```
∀ m ∈ 𝔐 :    Dec(sk, Enc(pk, m)) = m   (or ≠ ⊥)
```

In words: encrypting any valid message `m` with the public key and then decrypting the resulting ciphertext with the matching secret key yields the original message `m` (or a correctly defined decoding of the padded message). For RSA the mathematical property ` (m^e)^d ≡ m (mod n)` ensures this equality, provided the padding scheme is reversible and the keys are generated correctly.

Correctness is a minimal functional requirement; without it the scheme would not be usable as a public‑key encryption system.

## Earlier part 2

## Question B (4 points)

The standard notion of security for a PKE scheme is indistinguishability under chosen ciphertext attack, or IND-CCA for short. Define this security notion in terms of a security game played between a challenger and an adversary, taking care to define what it means for a scheme to be $(q_d, t, \epsilon)$-secure according to this notion. Explain why it is important in practice that a PKE scheme should satisfy the notion.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question B – IND‑CCA Security for Public‑Key Encryption

## 1. IND‑CCA Security Game

The standard notion of security for a public‑key encryption (PKE) scheme under **indistinguishability of ciphertexts against adaptive chosen‑ciphertext attacks** (IND‑CCA) is defined via a game between a **challenger** \(\mathcal{C}\) and an **adversary** \(\mathcal{A}\).

### 1.1. The PKE scheme
Let \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a PKE scheme with:
- security parameter \(\lambda\) (the length of the public key);
- message space \(\mathcal{M}_\lambda\);
- ciphertext space \(\mathcal{C}_\lambda\).
All three algorithms run in probabilistic polynomial time (PPT) in \(\lambda\).

### 1.2. Game description
The IND‑CCA game \(\mathsf{Game}^{\mathsf{IND\text{-}CCA}}_{\Pi}(\mathcal{A})\) proceeds as follows.

1. **Setup** – The challenger runs \((pk,sk) \leftarrow \mathsf{KGen}(1^{\lambda})\) and gives the public key \(pk\) to the adversary.
2. **Phase 1 – Adaptive decryption queries** – The adversary may issue up to \(q_d\) decryption queries.  For a query ciphertext \(c\in\mathcal{C}_\lambda\) the challenger replies with \(m = \mathsf{Dec}(sk,c)\) (or a special failure symbol \(\bot\) if decryption is undefined).  The adversary is *not* allowed to query the eventual challenge ciphertext; if it does, the game aborts and the adversary loses.
3. **Challenge** – The adversary outputs two equal‑length messages \(m_0,m_1 \in \mathcal{M}_\lambda\).  The challenger picks a random bit \(b\leftarrow\{0,1\}\) and computes the challenge ciphertext \(c^* \leftarrow \mathsf{Enc}(pk,m_b)\).  The ciphertext \(c^*\) is given to the adversary.
4. **Phase 2 – Adaptive decryption queries (post‑challenge)** – The adversary may continue to issue decryption queries, still respecting the total budget \(q_d\), but it must never query \(c^*\) (or any ciphertext that is trivially related to \(c^*\)).
5. **Guess** – Finally the adversary outputs a bit \(b'\).  The adversary **wins** iff \(b' = b\).

The **advantage** of \(\mathcal{A}\) in this game is defined as
\[
\mathrm{Adv}^{\mathsf{IND\text{-}CCA}}_{\Pi,\mathcal{A}}(\lambda) \;=\; \bigl|\Pr[ b' = b ] - 1/2 \bigr|.
\]
The probability is taken over the randomness of the key generation, the encryption algorithm, the challenger’s random bit \(b\) and any internal randomness of \(\mathcal{A}\).

## 2. \((q_d, t, \varepsilon)\)-security

A PKE scheme \(\Pi\) is said to be **\((q_d, t, \varepsilon)\)-IND‑CCA secure** if for every probabilistic polynomial‑time adversary \(\mathcal{A}\) that runs in time at most \(t\) and makes at most \(q_d\) decryption queries, the advantage satisfies
\[
\mathrm{Adv}^{\mathsf{IND\text{-}CCA}}_{\Pi,\mathcal{A}}(\lambda) \;\le\; \varepsilon(\lambda)\;,
\]
where \(\varepsilon\) is a negligible function in the security parameter \(\lambda\).  In other words, no efficient adversary with the given query budget can distinguish the encryption of the two chosen messages with probability significantly better than random guessing.

The three parameters play distinct roles:
- **\(q_d\)** captures the *adaptivity* of the adversary – it may request the decryption of up to \(q_d\) ciphertexts before and after seeing the challenge.
- **\(t\)** bounds the *running time* of the adversary, ensuring that the security claim only applies to PPT adversaries.
- **\(\varepsilon\)** quantifies the *maximum allowable advantage*; for a secure scheme \(\varepsilon(\lambda)\) must be negligible, i.e. smaller than any inverse‑polynomial function for sufficiently large \(\lambda\).

## 3. Practical importance of IND‑CCA security

1. **Protection against malleability attacks** – In many protocols an attacker can obtain valid ciphertexts and modify them (e.g., by flipping bits).  IND‑CCA security guarantees that such manipulations do not reveal any information about the underlying plaintext, because the attacker cannot distinguish the encryption of two chosen messages even with decryption access.

2. **Robustness of hybrid encryption** – Real‑world systems (e.g., TLS, PGP) use a *hybrid* construction: a symmetric key is encrypted with a PKE scheme and the remainder of the communication uses a symmetric cipher.  If the PKE layer were only IND‑CPA secure, an attacker could mount a *Cramer‑Shoup* style attack that extracts the symmetric key by querying the decryption oracle on carefully crafted ciphertexts.  IND‑CCA security prevents these attacks, making the overall hybrid scheme secure.

3. **Security of signatures of ciphertexts / non‑repudiation** – Some applications require that ciphertexts cannot be transformed into other valid ciphertexts for the same plaintext (non‑malleability).  IND‑CCA implies *non‑malleability under chosen‑ciphertext attacks* (NM‑CCA), which is the formal guarantee needed for such use‑cases.

4. **Composability** – Protocols are often composed, and a component that is only IND‑CPA secure can become a weak link when combined with other primitives that expose decryption oracles (e.g., key‑reuse, error‑revealing padding).  IND‑CCA security is a strong, composable guarantee; a scheme satisfying it can be safely reused in a larger protocol without re‑analysing decryption‑oracle interactions.

5. **Legal and standards compliance** – Modern cryptographic standards (e.g., NIST SP 800‑56B, ISO/IEC 18033‑4) explicitly require IND‑CCA security for public‑key encryption algorithms that are intended for general‑purpose use.  Deploying a scheme that does not meet this requirement would be non‑conforming and could invalidate security certifications.

In summary, IND‑CCA security formalises the intuition that *even an active adversary who can request decryptions of arbitrary ciphertexts (except the challenge) should learn nothing about which of two messages was encrypted*.  This is precisely the level of assurance needed for public‑key encryption to be used safely in real protocols, where attackers often have some control over the ciphertexts they see.

---
*End of answer.*
