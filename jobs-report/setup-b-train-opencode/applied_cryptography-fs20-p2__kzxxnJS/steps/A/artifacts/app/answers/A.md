# Problem 2 – Question A (Authenticated Encryption)

## IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)

A symmetric encryption scheme \(\Pi = (\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec})\) is said to be **IND‑CPA secure** if no efficient adversary can distinguish an encryption of one of two chosen plaintexts.

### IND‑CPA game
```
1.  (sk) ← KeyGen()          // secret key
2.  A receives pk (or simply the oracle access) and may query an encryption oracle:
        •  Enc(sk, ·) on any messages of its choice.
3.  A outputs two equal‑length messages m0, m1.
4.  A random bit b ← {0,1} is chosen.
5.  c* ← Enc(sk, mb) is given to A.
6.  A continues to query Enc(sk, ·) on any new messages (but never on mb again).
7.  A finally outputs a bit b'.
```
The adversary **wins** if \(b' = b\).

### Advantage
\[\mathrm{Adv}_{\Pi}^{\text{IND‑CPA}}(A) = \big| \Pr[ b' = b ] - 1/2 \big|.\]
The probability is taken over the random key, the random choice of \(b\), and any internal randomness of \(A\) and the scheme.

### Security requirement
\(\Pi\) is IND‑CPA secure if for every probabilistic polynomial‑time (PPT) adversary \(A\) that runs in time \(t\) and makes at most \(q\) encryption queries, the advantage is negligible in the security parameter \(\lambda\):
\[ \mathrm{Adv}_{\Pi}^{\text{IND‑CPA}}(A) \leq \mathrm{negl}(\lambda).\]
In other words, any adversary whose resources (time, memory, number of queries) are bounded by a polynomial in \(\lambda\) has only a negligible chance of distinguishing the two messages.

---

## INT‑CTXT (Integrity of Ciphertexts)

Integrity means that an adversary cannot produce a new ciphertext that will be accepted as valid by the decryption algorithm.

### INT‑CTXT game
```
1.  (sk) ← KeyGen()
2.  A receives oracle access to Enc(sk,·).
3.  A may obtain any number of ciphertexts ci = Enc(sk, mi).
4.  A outputs a ciphertext \hat{c}.
5.  The challenger runs m̂ ← Dec(sk, \hat{c}).
6.  If m̂ ≠ ⊥ (i.e., decryption does not output the reject symbol) and \hat{c} was not previously returned by the encryption oracle,
    the adversary wins.
```
The restriction that \(\hat{c}\) was never given by the encryption oracle prevents trivial wins by replaying a legitimate ciphertext.

### Advantage
\[\mathrm{Adv}_{\Pi}^{\text{INT‑CTXT}}(A) = \Pr[\text{A wins the game}].\]
Again the probability is over the random key and any randomness of \(A\) and the scheme.

### Security requirement
\(\Pi\) provides ciphertext integrity if for every PPT adversary \(A\) that runs in time \(t\) and makes at most \(q\) encryption queries,
\[ \mathrm{Adv}_{\Pi}^{\text{INT‑CTXT}}(A) \leq \mathrm{negl}(\lambda).\]
Thus any feasible adversary has only a negligible probability of forging a fresh, accepted ciphertext.

---

## Authenticated Encryption (AE)

A symmetric scheme \(\Pi\) is **authenticated‑encryption secure** (AE‑secure) when it satisfies both IND‑CPA and INT‑CTXT security simultaneously. Formally, for any PPT adversary \(A\) that is given access to both the encryption oracle (as in IND‑CPA) and the decryption oracle (restricted to reject ciphertexts it previously received), the combined advantage is the sum of the two individual advantages:
\[\mathrm{Adv}_{\Pi}^{\text{AE}}(A) = \mathrm{Adv}_{\Pi}^{\text{IND‑CPA}}(A) + \mathrm{Adv}_{\Pi}^{\text{INT‑CTXT}}(A).\]
The scheme is AE‑secure if this combined advantage is negligible for all PPT adversaries. In practice we prove the two properties separately; the composition theorem then guarantees that a scheme achieving both is a secure authenticated‑encryption scheme.

---

**Summary:**
- **IND‑CPA** prevents an adversary from learning any information about the plaintext from ciphertexts, even when it can choose plaintexts to encrypt.
- **INT‑CTXT** prevents an adversary from creating a new ciphertext that will be accepted as valid.
- An **AE** scheme is secure when both advantages are negligible for any adversary whose computational resources are bounded by a polynomial in the security parameter.
