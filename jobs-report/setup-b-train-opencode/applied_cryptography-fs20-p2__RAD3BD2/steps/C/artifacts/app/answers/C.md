# Problem 2 – Authenticated Encryption

## Question C – Why *Encrypt‑and‑MAC* (E&M) is not generically secure (2 points)

### 1. What “generic security’’ means
In the setting of **generic composition**, we treat the encryption primitive \(\Pi_E\) and the MAC primitive \(\Pi_M\) as *black‑boxes* that satisfy only their standard security definitions:
- \(\Pi_E\) is IND‑CPA secure (confidentiality) and may be **any** symmetric‑encryption scheme meeting that definition.
- \(\Pi_M\) is SUF‑CMA secure (unforgeability) and may be **any** MAC scheme meeting that definition.
A composition is *generically secure* if **for every** pair \((\Pi_E,\Pi_M)\) with these properties, the resulting AE construction satisfies both IND‑CPA and INT‑CTXT security.  In other words, the security proof must rely **only** on the IND‑CPA guarantee of the encryption and the SUF‑CMA guarantee of the MAC; it may not require any extra structure (e.g., ciphertext integrity, injectivity, or additional checks) of the underlying primitives.

### 2. The E&M construction
Recall the Encrypt‑and‑MAC (E&M) scheme:
```
KeyGen:    (k_E , k_M) ← KGen_E() × KGen_M()
Enc(m,ad): c ← Enc_{k_E}(ad,m)          // ciphertext only
          t ← Tag_{k_M}(m)            // MAC on the *plaintext*
          output (c , t)
Dec(c,t):  m ← Dec_{k_E}(c)
          if Vfy_{k_M}(m,t)=⊥ then ⊥ else m
```
The MAC authenticates the *plaintext* while the ciphertext is sent separately.

### 3. Why E&M fails generic security – an explicit attack
Because the tag does **not** depend on the ciphertext, the MAC does not bind the ciphertext to the message.  This allows an adversary to produce a new ciphertext that is accepted without ever breaking the IND‑CPA or SUF‑CMA assumptions.

**Attack model (INT‑CTXT game).**
1. The challenger generates \(k=(k_E,k_M)\) and gives the adversary the encryption oracle \(\mathsf{Enc}_k\).
2. The adversary chooses a message \(m\) of its own (it may be any string of its choosing) and queries the encryption oracle twice, obtaining two *independent* ciphertexts
   \[c_1 \gets \mathsf{Enc}_{k_E}(ad,m),\qquad c_2 \gets \mathsf{Enc}_{k_E}(ad,m).\]
   Because the encryption scheme is IND‑CPA, the two ciphertexts are *different* with overwhelming probability (the encryption is randomized).  Both queries are legitimate – the INT‑CTXT game allows any number of encryption queries.
3. The adversary also obtains the MAC tag for \(m\) (the tag is computed locally from the MAC key, which the adversary does **not** know; however, in the E&M construction the tag is *output* together with the ciphertext, so the adversary receives \(t \gets \mathsf{Tag}_{k_M}(m)\) from the first encryption query).
4. The adversary now outputs the pair \((c_2, t)\) as its forgery.

**Why this is a successful forgery.**
- The ciphertext \(c_2\) was **not** among the ciphertexts previously returned by the encryption oracle (the game records the exact pair \((c, t)\); only \(c_1\) was returned together with the tag \(t\)).  Hence the forgery is *new*.
- Decryption proceeds as
  \[m' \gets \mathsf{Dec}_{k_E}(c_2) = m,\]
  because both \(c_1\) and \(c_2\) encrypt the *same* plaintext \(m\).
  The MAC verification then computes \(\mathsf{Vfy}_{k_M}(m',t)\), which succeeds because \(t\) is a valid tag for \(m\).
- Consequently the adversary wins the INT‑CTXT game with probability **exactly** the probability that the encryption scheme ever returns *identical* ciphertexts on two independent encryptions of the same message – a negligible event for any proper randomized encryption.  Hence the adversary wins with non‑negligible probability (essentially 1).

The attack never required:
- breaking the IND‑CPA confidentiality of \(\Pi_E\) (the adversary never learns any information about *other* messages), nor
- forging a MAC tag for a *new* plaintext (the tag is for the original \(m\), which the adversary already possesses).
Thus the E&M composition does **not** inherit the INT‑CTXT security of its components; it is insecure *generically*.

### 4. Formal statement of failure
There exists a pair \((\Pi_E,\Pi_M)\) such that:
- \(\Pi_E\) is IND‑CPA secure (e.g., any standard probabilistic symmetric‑cipher like AES‑CTR),
- \(\Pi_M\) is SUF‑CMA secure (e.g., HMAC‑SHA‑256),
- Yet the E&M construction built from them admits a PPT adversary \(\mathcal{F}\) with
  \[\operatorname{Adv}^{\mathrm{int	ext{-}ctxt}}_{\mathcal{F}}(\lambda) \ge 1 - \operatorname{negl}(\lambda).

Therefore the E&M method is **not generically secure**; it does not yield an authenticated‑encryption scheme for arbitrary IND‑CPA encryption and SUF‑CMA MAC primitives.  The lack of binding between ciphertext and tag is the root cause, which is why the accepted best‑practice composition is **Encrypt‑then‑MAC**.
