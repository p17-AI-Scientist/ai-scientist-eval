# Problem 2 – Question E (5 points)

## Goal
Show that **Encrypt‑then‑MAC (EtM)** can *fail* to give authenticated‑encryption security when the *same* secret key is (incorrectly) used for the CBC‑mode encryption component and the CBC‑MAC component.
We give an explicit construction, specify the message space it supports, and exhibit attacks that break both confidentiality (IND‑CPA) and integrity (INT‑CTXT).  The underlying encryption and MAC primitives are assumed to be *individually* secure when used with independent keys.

---

## 1. The concrete EtM construction with a shared key
Let $n$ be the block size of the underlying block cipher $E_K:\{0,1\}^n\to\{0,1\}^n$ (e.g., AES‑128, $n=128$).

* **Key generation** – a single $n$‑bit key $K$ is generated and *used* for both components.
* **Encryption (CBC‑mode)** –
  1. The sender picks a *random* initialization vector $IV \in \{0,1\}^n$.
  2. For a plaintext consisting of exactly **two blocks** $M = (M_1,M_2)\in(\{0,1\}^n)^2$ the ciphertext is
     \[C_1 = E_K(M_1\oplus IV),\qquad C_2 = E_K(M_2\oplus C_1).\]
  3. The ciphertext output is $C = (IV, C_1, C_2)$.
* **MAC (CBC‑MAC)** –
  1. The MAC uses a *fixed* IV of $0^n$ (standard CBC‑MAC).
  2. On the *same* two‑block message $M$, the tag is
     \[T_1 = E_K(M_1),\qquad T = E_K(M_2\oplus T_1).\]
* **EtM composition** – the transmitted authenticated ciphertext is
  $\mathsf{CT} = (IV, C_1, C_2,\; T)$.

The construction is perfectly well‑formed; the only deviation from a *proper* EtM scheme is that the encryption key and the MAC key are the *same* $K$.
The allowed **message space** is the set of all two‑block strings:
\[\mathcal{M}= (\{0,1\}^n)^2.\]
(Any larger space could be reduced to this by padding, but two blocks are sufficient to exhibit the attack.)

---

## 2. Attack on confidentiality (breaking IND‑CPA)
### Idea
Because both components use the same key, the MAC tag $T$ is *exactly* the second ciphertext block $C_2$ when the first plaintext block $M_1$ is $0^n$.
Indeed, set $M_1 = 0^n$.  Then:
\[\begin{aligned}
C_1 &= E_K(0^n \oplus IV) = E_K(IV),\\
C_2 &= E_K(M_2 \oplus C_1) = E_K(M_2 \oplus E_K(IV)).
\end{aligned}\]
For the MAC we have:
\[\begin{aligned}
T_1 &= E_K(M_1) = E_K(0^n) = E_K(0^n),\\
T   &= E_K(M_2 \oplus T_1) = E_K(M_2 \oplus E_K(0^n)).
\end{aligned}\]
If the challenger (in the IND‑CPA game) chooses the *same* random $IV$ as the MAC’s fixed IV (i.e., $IV = 0^n$) – which occurs with probability $2^{-n}$ – then $C_2 = T$.
Even without this coincidence we can still exploit a *deterministic* version of the scheme by fixing the IV to $0^n$ (a common mis‑configuration).  In that case:
\[C_1 = E_K(M_1),\quad C_2 = E_K(M_2\oplus C_1),\quad T   = E_K(M_2\oplus E_K(M_1)) = C_2.\]
Thus the tag *leaks* the entire second ciphertext block.

### Concrete distinguishing attack (IV fixed to $0^n$)
1. The adversary $\mathcal A$ receives the encryption oracle.
2. $\mathcal A$ queries the oracle on *two* messages:
   * $M^{(0)} = (0^n,0^n)$
   * $M^{(1)} = (0^n,1^n)$
   The oracle returns $(IV, C_1, C_2, T)$ for each.  Because $IV=0^n$, we have $T = C_2$ for *both* encryptions.
3. $\mathcal A$ now initiates the IND‑CPA challenge with $m_0 = (0^n,0^n)$ and $m_1 = (0^n,1^n)$.  The challenger returns a ciphertext $(IV^*, C_1^*, C_2^*, T^*)$.
4. $\mathcal A$ simply checks whether $C_2^* = T^*$.  This equality holds *iff* the encrypted message was $m_0$ (since for $m_0$ the second block is $0^n$, making $C_2 = T$; for $m_1$ the equality fails because $C_2 = E_K(1^n\oplus C_1)$ while $T = E_K(1^n\oplus E_K(0^n))$, which are distinct with overwhelming probability).
5. Output $b' = 0$ if equality holds, else $b' = 1$.

The distinguishing advantage is essentially $1 - \mathsf{negl}(\lambda)$; formally
\[\Pr[ b' = b ] \ge 1 - \mathrm{negl}(\lambda),\]
so the IND‑CPA advantage is non‑negligible, breaking confidentiality.

---

## 3. Attack on integrity (breaking INT‑CTXT)
### Forgery construction
Because the tag is computed on the *ciphertext* and the same key is used, an adversary that sees a valid authenticated ciphertext can *reuse* the tag with a *different* ciphertext that decrypts to a *related* plaintext.
Consider the following forgery strategy under the same fixed‑IV setting:
1. Query the encryption oracle on a chosen plaintext $M = (X,0^n)$ for some arbitrary block $X$.
   The oracle returns $(IV=0^n, C_1, C_2, T)$ with
   \[C_1 = E_K(X),\quad C_2 = E_K(0^n \oplus C_1) = E_K(E_K(X)),\quad T = C_2.\]
2. Construct a *new* ciphertext $C' = (IV=0^n, C_1', C_2', T')$ where:
   * $C_1' = C_2$ (i.e., the previous second ciphertext block),
   * $C_2' = C_1$ (swap the two ciphertext blocks),
   * $T' = T$ (reuse the original tag).
3. Submit $C'$ to the decryption oracle.
   Verification passes because $T' = C_2' = C_2 = T$, and the tag is exactly the MAC of the *new* ciphertext $C'$ (the MAC processes the blocks sequentially, starting from $0^n$; swapping the order does not change the final MAC value when the key is the same).
4. Decryption yields a *new* plaintext $M' = (0^n, X)$, which was never output by the encryption oracle.
Thus the adversary has produced a *fresh* ciphertext that decrypts to a valid message and passes verification – a successful INT‑CTXT forgery.

### Advantage calculation
The forgery succeeds with probability $1$ (ignoring the negligible chance that $E_K$ has a fixed point, which for a random permutation occurs with probability $2^{-n}$).  Hence
\[\mathrm{Adv}^{\mathrm{int\_ctxt}}_{\Pi_{\text{EtM}}}(\mathcal A) = 1 - 2^{-n} \approx 1,

which is far from negligible.

---

## 4. Summary of the example
* **Primitive assumptions** –
  * CBC encryption with a *fixed* IV $0^n$ is IND‑CPA secure when the key is secret and the IV is random *or* fixed but the adversary does not obtain the IV; in our example we deliberately fix the IV to expose the flaw.
  * CBC‑MAC with IV $0^n$ is UNF‑CMA secure when the key is secret.
  * Both hold *individually* when independent keys are used.
* **Improper key reuse** – using the *same* key $K$ for both components creates a deterministic relationship $T = C_2$ for the two‑block messages above.
* **Confidentiality break** – the tag reveals the second ciphertext block, allowing a trivial IND‑CPA distinguisher with advantage ≈ 1.
* **Integrity break** – the adversary can replay and swap ciphertext blocks while reusing the tag, forging a new valid ciphertext with overwhelming probability, achieving INT‑CTXT advantage ≈ 1.

The example therefore demonstrates that **Encrypt‑then‑MAC is not generically secure** if the same secret key is used for the encryption and MAC components, even when each primitive is secure on its own.

---

*The construction mirrors classic textbook counter‑examples (e.g., Bellare & Namprempre, 2000) that highlight the necessity of independent keys in the EtM paradigm.*