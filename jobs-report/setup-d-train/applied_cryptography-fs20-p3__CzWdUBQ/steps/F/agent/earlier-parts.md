# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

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

## Earlier part 3

## Question C (2 points)

Explain why a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question C – Deterministic Encryption and IND‑CCA Security

A public‑key encryption (PKE) scheme 
\(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) is **IND‑CCA secure** if no PPT adversary \(\mathcal{A}\) can win the IND‑CCA game with non‑negligible advantage.  The game gives the adversary

* the public key \(pk\),
* unlimited (polynomial) time to make at most \(q_d\) decryption queries (never on the challenge ciphertext),
* a challenge ciphertext \(c^{*}=\mathsf{Enc}(pk,m_b)\) for two messages \(m_0,m_1\) of its choice, and
* a final guess \(b'\) of the hidden bit \(b\).
The adversary wins if \(b'=b\).

If the encryption algorithm \(\mathsf{Enc}\) is **deterministic**, i.e. for a fixed public key and a fixed message it always returns the same ciphertext, the scheme cannot satisfy IND‑CCA (indeed it cannot even satisfy the weaker IND‑CPA).  The reason is that the adversary can compute the challenge ciphertext itself and compare it to the challenge it receives.

---

## Formal argument

1. **Setup.** The adversary receives the public key \(pk\) from the challenger.

2. **Choice of challenge messages.** The adversary selects two *distinct* messages \(m_0,m_1\) (the game requires equal length, which we respect).

3. **Deterministic encryption.** Because \(\mathsf{Enc}\) is deterministic, the adversary can locally evaluate
   \[c_0 = \mathsf{Enc}(pk,m_0), \qquad c_1 = \mathsf{Enc}(pk,m_1).
   \]
   This requires no oracle – the algorithm is public and runs in polynomial time.

4. **Challenge phase.** The challenger picks a random bit \(b\) and returns the challenge ciphertext
   \[c^{*}=\mathsf{Enc}(pk,m_b)\]
   to the adversary.

5. **Comparison.** The adversary simply checks which of the two locally computed ciphertexts matches the challenge:
   * If \(c^{*}=c_0\) then it outputs \(b'=0\).
   * Otherwise (by correctness of the scheme, \(c^{*}\) must equal \(c_1\)) it outputs \(b'=1\).

6. **Success probability.** The above algorithm always outputs the correct bit, i.e.
   \[\Pr[b'=b]=1.
   \]
   Consequently the adversary’s advantage is
   \[\text{Adv}^{\text{IND‑CCA}}_{\Pi,\mathcal{A}} = |1-\tfrac12| = \tfrac12,\]
   which is *non‑negligible* (in fact maximal).

Because the IND‑CCA definition demands that **any** PPT adversary have at most negligible advantage, a deterministic encryption scheme violates the definition.

---

## Intuition

Determinism leaks equality information: two encryptions of the same plaintext under the same public key produce identical ciphertexts.  In the IND‑CCA game the adversary does not need the decryption oracle at all; it can break the game by *re‑encrypting* the two challenge messages and performing a trivial equality test.  Hence deterministic PKE lacks semantic security (IND‑CPA) and therefore cannot be IND‑CCA secure.

---

**Conclusion:** A PKE scheme whose encryption algorithm is deterministic cannot be IND‑CCA secure, because an efficient adversary can always recover the hidden challenge bit by encrypting the two challenge messages itself and comparing the results with the received challenge ciphertext. This yields a distinguishing advantage of ½, contradicting the negligible‑advantage requirement of IND‑CCA security.

## Earlier part 6

## Question E (10 points)

A developer proposes to use the textbook RSA-based encryption scheme in a protocol to transport a 256-bit session key $K$ from a client to a remote server over a network. The developer knows he should avoid small $e$ and also use a hash function to break up algebraic relationships. So he proceeds as follows. The client selects $R$ uniformly at random from $\{0, 1\}^{1024}$, interprets $R$ as a 1024-bit integer, and then computes an RSA ciphertext $C$ via $C = R^e \bmod N$. Here $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1$. Ciphertext $C$ is then sent to the server over the network. The server uses textbook RSA decryption on $C$ to recover an integer $R'$, truncates $R'$ to its least significant 1024 bits, and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client; this message is intended to confirm that the server has successfully obtained the session key. The key $K$ is also used to protect subsequent exchanges of data between the client and server.

The developer claims that his scheme is secure because it encrypts random values, hashes them to make the session keys using a collision-resistant hash function, avoids small $e$, and uses a large modulus.

Disprove this claim by describing a practical attack that recovers $K$ for any session. Your answer should include a discussion of the practicality and an analysis of the efficiency of your attack. (Hint: let $C^*$ denote the RSA ciphertext in a target session and consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$.)

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 6

# Part E – Attack on the proposed RSA‑based key transport

**Claim to refute** – The developer argues that the scheme is secure because
* a random 1024‑bit value `R` is encrypted with textbook RSA,
* the public exponent is `e = 2^{16}+1` (so “not small”),
* the result is truncated to the least‑significant 1024 bits and finally
* a collision‑resistant hash (SHA‑256) is applied.

We show a *practical chosen‑ciphertext attack* that recovers the session key
`K = SHA‑256(R)` for **any** execution of the protocol.
The attack follows directly from the homomorphic property of textbook RSA and
the server’s deterministic truncation.

---

## 1.  Observations about the server’s computation

* RSA encryption is multiplicative:
  \[ (a\cdot b)^{e} \equiv a^{e}\,b^{e} \pmod N. \]
* The server decrypts a ciphertext `C` by computing
  \[ R' = C^{d} \bmod N. \]
* Afterwards it **truncates** `R'` to the least‑significant 1024 bits:
  \[ \tilde R = R' \bmod 2^{1024}. \]
  Because the modulus `N` is 3072 bits, `N > 2^{1024}` and therefore the
  truncation is simply a reduction modulo `2^{1024}`.
* The final session key is
  \[ K = \text{SHA‑256}(\tilde R). \]

## 2.  Exploiting the multiplicative property

Let `C^{*}` be the legitimate ciphertext of a target session, i.e. 
`C^{*}=R^{e} \bmod N` with the (unknown) random value `R`.
For any integer `t ≥ 0` the attacker can construct the *modified ciphertext*

\[ C_{t} \;=\; 2^{e t}\, C^{*} \bmod N. \tag{1}\]

Because RSA is homomorphic, the server’s decryption yields

\[ R'_{t} \;=\; (2^{t} R)^{e d} \bmod N \;=\; 2^{t} R \bmod N. \]
The subsequent truncation gives
\[ \tilde R_{t} \;=\; R'_{t} \bmod 2^{1024} \;=\; (2^{t} R) \bmod 2^{1024}. \tag{2}\]
Thus the server will finally use the key
\[ K_{t}=\text{SHA‑256}\bigl((2^{t}R)\bmod 2^{1024}\bigr). \]
The attacker controls `t` and receives from the server an **authenticated‑
encryption** of a *publicly known* fixed message `M` encrypted under `K_{t}`.
Because the AE scheme (e.g. AES‑GCM) is public, the attacker can test a guessed
key by trying to decrypt the ciphertext and checking the MAC.
Hence the attacker possesses an **oracle**:
for any `t` it can obtain a ciphertext that *accepts* exactly the key `K_{t}`.

## 3.  Recovering the full 1024‑bit value `R`

Equation (2) shows that `\tilde R_{t}` is just the left‑shift of `R` by `t`
bits, reduced modulo `2^{1024}`.  Consequently:
* for `t = 1023` the low 1024 bits consist solely of the **least‑significant
  bit** `b_{0}` of `R` placed at the most‑significant position:
  \[ \tilde R_{1023}= b_{0}\,2^{1023}. \]
* for `t = 1022` the low bits contain the two least‑significant bits
  `b_{0}b_{1}` shifted left by 1022, and so on.

The attacker proceeds iteratively:
1. **Query `t = 1023`.**  There are only two possible values for `\tilde R_{1023}`
   (corresponding to `b_{0}=0` or `1`).  The attacker tries the two candidate
   keys
   \[ K^{(0)} = \text{SHA‑256}(0),\qquad K^{(1)} = \text{SHA‑256}(2^{1023}) \]
   to decrypt the received ciphertext.  Exactly one will succeed – that gives
   `b_{0}`.
2. **Query `t = 1022`.**  Now the attacker knows `b_{0}` and must decide the
   next bit `b_{1}`.  The four possibilities for the least‑significant two bits
   are `00,01,10,11`.  For each candidate `x\in\{0,1,2,3\}` the attacker forms
   \[ \tilde R_{1022}(x)= x\,2^{1022} \] and tests the corresponding key
   `SHA‑256(\tilde R_{1022}(x))`.  The correct key is identified, revealing
   `b_{1}`.
3. **Continue decreasing `t`.**  At step `k` (`t = 1024‑k`) the attacker has
   already recovered the `k‑1` least‑significant bits of `R`.  There are only
   two possibilities for the next bit, so a single trial‑and‑error test
   identifies it.

The process requires exactly **1024 queries** to the server and at most **2
hash / decrypt attempts per query**.  All operations are *polynomial* (the
hash and AE decryption are negligible).  The total work is on the order of a
few thousand inexpensive cryptographic operations, which is trivially
practical on any modern machine.

Once all bits `b_{0},…,b_{1023}` are known, the attacker has reconstructed the
original random value `R`.  The session key is then obtained directly as
\[ K = \text{SHA‑256}(R). \]

## 4.  Why the developer’s arguments do not help
* **“Avoid small `e`.”**  The exponent `65537` is indeed not “tiny”, but the
  attack does **not** rely on small‑exponent weaknesses; it uses the **multiplicative** nature of *any* RSA exponent.
* **“Hash the random value.”**  Hashing only hides `R` if the attacker cannot
  obtain *any* information about the pre‑hash value.  The chosen‑ciphertext
  queries give the attacker exactly the *bits* of `R` (via the shift‑truncation
  relationship), so the hash becomes irrelevant.
* **“Large modulus.”**  The large 3072‑bit modulus simply ensures that the
  truncation to 1024 bits is well‑defined; it does **not** prevent the above
  recovery because the attacker never needs to invert the RSA operation –
  the server does the decryption for him.

## 5.  Efficiency and practicality
| Step | Operations | Cost (≈) |
|------|------------|----------|
| Create `C_t` | one modular multiplication (`2^{e t}`·`C*` mod `N`) | negligible (fast exponentiation) |
| Server decryption & truncation | one RSA decryption, one modulo `2^{1024}` | performed by the server (attacker just sends data) |
| Key test | compute SHA‑256 of a 1024‑bit candidate, perform one AE decryption & MAC check | < 1 µs on a laptop |
| Number of rounds | 1024 queries, ≤2 tests per query | ~2 k SHA‑256 / AE ops total |

Overall runtime is well under a second on a modest workstation; network latency
dominates, but even with typical Internet round‑trip times the whole attack
finishes in a matter of minutes.

---

## 6.  Conclusion
The protocol is **insecure**.  By exploiting RSA’s multiplicative property and
the server’s deterministic truncation, an adversary can recover every bit of the
random value `R` with only 1024 adaptive chosen‑ciphertext queries and a few
thousand cheap hash/decryption operations.  Consequently the session key
`K = SHA‑256(R)` is recovered, breaking confidentiality for the entire session.
The developer’s informal arguments about “large exponent”, “large modulus” and
“collision‑resistant hash” do not address this fundamental chosen‑ciphertext
vulnerability.
