# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

## Question B (6 points)

One way to build an AE scheme is to compose a symmetric encryption scheme and a MAC scheme. There are three options for doing so: EtM, MtE and E&M. Given a symmetric encryption scheme with algorithms (KGen$_E$, Enc, Dec) and a MAC scheme with algorithms (KGen$_M$, Tag, Vfy), describe each of these options.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question B – Authenticated‑Encryption Composition (6 points)

We are given two independent symmetric primitives:

* **Encryption scheme**  \(\Pi_E = (\text{KGen}_E,\;\text{Enc},\;\text{Dec})\)
* **MAC scheme**         \(\Pi_M = (\text{KGen}_M,\;\text{Tag},\;\text{Vfy})\)

Both schemes are assumed to be *correct*: for any key \(k\) and any message \(m\) we have
\[ \text{Dec}_k(\text{Enc}_k(m)) = m \qquad\text{and}\qquad \text{Vfy}_k(m,\text{Tag}_k(m)) = \text{accept}. \]

The three standard generic compositions that turn \((\Pi_E,\Pi_M)\) into an **authenticated‑encryption (AE) scheme** are:

---

## 1. Encrypt‑then‑MAC (EtM)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Generate independent keys
\[ k_E \leftarrow \text{KGen}_E(),\quad k_M \leftarrow \text{KGen}_M() \]
| **Encryption** | 1. Compute the ciphertext \(c = \text{Enc}_{k_E}(m)\).
2. Compute a tag over the *ciphertext* (and optionally associated data \(ad\))
   \[ t = \text{Tag}_{k_M}(c) \] (or \(t = \text{Tag}_{k_M}(c \| ad)\) ).
3. Output the pair \((c, t)\).
| **Decryption** | 1. Verify the tag first:
   \[ \text{Vfy}_{k_M}(c, t) = \text{accept}? \]
   If verification fails, output \(\perp\).
2. Otherwise decrypt:
   \[ m = \text{Dec}_{k_E}(c) \] and output \(m\).

**Rationale.**  The MAC authenticates the *ciphertext*, which is already the result of the confidentiality transformation.  Any modification of \(c\) is detected before the potentially dangerous decryption step, eliminating ciphertext‑malleability attacks.  If \(\Pi_E\) is IND‑CPA and \(\Pi_M\) is strongly unforgeable (UF‑CMA), the resulting construction is IND‑CCA and INT‑CTXT secure, i.e. a secure AE scheme.

---

## 2. MAC‑then‑Encrypt (MtE)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Same as EtM: \(k_E \leftarrow \text{KGen}_E(),\; k_M \leftarrow \text{KGen}_M()\).
| **Encryption** | 1. Compute a MAC on the *plaintext* (and optional associated data \(ad\)):
   \[ t = \text{Tag}_{k_M}(m) \] (or \(t = \text{Tag}_{k_M}(m \| ad)\)).
2. Concatenate the message and the tag, then encrypt the whole string:
   \[ c = \text{Enc}_{k_E}(m \| t) \].
3. Output the ciphertext \(c\) alone (the tag is hidden inside).
| **Decryption** | 1. Decrypt the ciphertext:
   \[ m\|t = \text{Dec}_{k_E}(c) \].
2. Split the result into a candidate message \(m'\) and tag \(t'\).
3. Verify the tag with the MAC key:
   \[ \text{Vfy}_{k_M}(m', t') = \text{accept}? \]
   If verification succeeds output \(m'\), otherwise output \(\perp\).

**Rationale.**  The MAC protects the *plaintext* but is itself encrypted.  Correctness follows because decryption recovers exactly the original \((m,t)\).  However, security is weaker: an attacker who can modify the ciphertext may cause controlled changes in the decrypted plaintext before verification, potentially leading to *chosen‑ciphertext* attacks unless the encryption scheme is already CCA‑secure.  Consequently, MtE does **not** automatically yield a secure AE scheme from merely IND‑CPA encryption and a UF‑CMA MAC.

---

## 3. Encrypt‑and‑MAC (E&M)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Independent keys as before: \(k_E \leftarrow \text{KGen}_E(),\; k_M \leftarrow \text{KGen}_M()\).
| **Encryption** | 1. Encrypt the plaintext:
   \[ c = \text{Enc}_{k_E}(m) \].
2. Compute a MAC *directly on the plaintext* (or on associated data):
   \[ t = \text{Tag}_{k_M}(m) \] (or \(t = \text{Tag}_{k_M}(m \| ad)\)).
3. Output the pair \((c, t)\).
| **Decryption** | 1. Decrypt the ciphertext to obtain a candidate message \(m' = \text{Dec}_{k_E}(c)\).
2. Verify the MAC on \(m'\):
   \[ \text{Vfy}_{k_M}(m', t) = \text{accept}? \]
   If verification passes output \(m'\); otherwise output \(\perp\).

**Rationale.**  The MAC authenticates the *plaintext* while the ciphertext provides confidentiality.  Because verification happens **after** decryption, the construction is vulnerable to the same type of malleability issues as MtE unless the encryption algorithm is already CCA‑secure.  When the encryption scheme is IND‑CCA (or an authenticated‑encryption scheme by itself) and the MAC is UF‑CMA, the E&M composition is secure, but the security guarantee does not follow from IND‑CPA alone.

---

## Summary of the three generic compositions

| Construction | What is MAC’ed? | Order of operations | Typical security guarantee (assuming only IND‑CPA encryption + UF‑CMA MAC) |
|--------------|----------------|--------------------|---------------------------------------------------|
| **EtM**      | Ciphertext (or ciphertext‖AD) | Encrypt → MAC | Provides IND‑CCA and INT‑CTXT, i.e. a *secure* AE scheme |
| **MtE**      | Plaintext (tag is encrypted) | MAC → Encrypt | Does **not** automatically give CCA security; can be broken with ciphertext‑malleability attacks |
| **E&M**      | Plaintext (tag sent separately) | Encrypt **and** MAC (parallel) | Same limitation as MtE – security depends on the encryption being already CCA‑secure |

All three constructions use *independent* keys \(k_E\) and \(k_M\); re‑using a key across the two primitives would invalidate the security proofs.

---

*The above description fully specifies the algorithms for each composition and explains why **Encrypt‑then‑MAC** is the preferred generic method for building a provably secure authenticated‑encryption scheme.*

## Earlier part 5

## Question E (5 points)

Show by means of an example involving CBC-mode encryption and CBC-MAC that the EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. You may consider a restricted message space in your scheme, but you must state clearly what message space your EtM example supports. You should show that your EtM example fails to achieve both confidentiality and integrity, giving details of attacks and adversarial advantages against both notions for your specific EtM example. You do *not* need to establish the security of the symmetric encryption and MAC scheme components, but they should meet appropriate security notions.

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 5

# Question E – Failure of Encrypt‑then‑MAC with Key Reuse (5 points)

**Construction under consideration**

* **Block cipher**: a fixed‑key PRP $E_K:\{0,1\}^{128}\to\{0,1\}^{128}$.
* **Encryption**: CBC‑mode with **IV = 0\!^{{128}}** (deterministic for simplicity).  For a two‑block plaintext $M = M_1\|M_2$ the ciphertext is
  $$\begin{aligned}
  C_1 &= E_K(M_1),\\
  C_2 &= E_K(M_2\oplus C_1),
  \end{aligned}$$
  and the ciphertext is $C = C_1\|C_2$.
* **MAC**: CBC‑MAC computed *over the ciphertext* $C$ with **the same key $K$** and with a zero IV (the standard definition of CBC‑MAC).
  $$\begin{aligned}
  T_1 &= E_K(C_1),\\
  T   &= E_K(C_2\oplus T_1).
  \end{aligned}$$
* **Encrypt‑then‑MAC (EtM)**: output the pair $(C,T)$.

We deliberately **reuse the key $K$** for both the encryption and the MAC.  The message space is **restricted to exactly two 128‑bit blocks**; no associated data and the IV is fixed to zero.  This restriction makes the algebraic relations easy to analyse while still being non‑trivial.

---

## 1. Integrity attack (forgery)

Take two messages $M$ and $M'$ of the allowed form and obtain their encrypt‑then‑mac pairs from the encryption oracle:

* $M = 0^{128}\|0^{128}$
  * $C_1 = E_K(0^{128})$
  * $C_2 = E_K(0^{128}\oplus C_1)=E_K(C_1)$
  * $T = E_K(C_2\oplus E_K(C_1)) = E_K(E_K(C_1)\oplus E_K(C_1)) = E_K(0^{128}) = C_1$
  * Hence the tag equals the **first ciphertext block**: $T = C_1$.

* $M' = X\|0^{128}$ for an *arbitrary* first block $X$ (chosen by the attacker).  Let the corresponding ciphertext be $C'_1=E_K(X)$ and $C'_2=E_K(0^{128}\oplus C'_1)=E_K(C'_1)$.  The MAC for this ciphertext is
  $$T' = E_K(C'_2\oplus E_K(C'_1)) = E_K(E_K(C'_1)\oplus E_K(C'_1)) = E_K(0^{128}) = C'_1.$$
  Again the tag equals the first ciphertext block.

**Forgery:**  The adversary now builds a *new* ciphertext $\tilde C = C'_1\|C_2$ and uses the tag $\tilde T = C'_1$.
Because of the computation above, $\tilde T$ is a *valid* CBC‑MAC on $\tilde C$ under the same key $K$:
$$\tilde T = E_K(\tilde C_2 \oplus E_K(\tilde C_1)) = E_K(C_2 \oplus E_K(C'_1)),$$
but $C_2 = E_K(C_1)$ and $E_K(C'_1)=C'_2$, so the expression reduces to $E_K(0^{128})$, which is exactly $C'_1 = \tilde T$.
Thus the pair $(\tilde C,\tilde T)$ passes verification **without ever having been produced by the encryption oracle**.

*Adversarial advantage against INT‑CTXT:*  The forging probability is 1 (the attack always succeeds), so
$$\operatorname{Adv}^{\text{INT‑CTXT}} = 1,$$
which is non‑negligible.

---

## 2. Confidentiality attack (IND‑CPA break)

From the previous observation we have a deterministic relationship:
$$T = \text{first block of } C.$$
Hence the tag leaks the first ciphertext block directly.  Since CBC encryption with a **fixed IV** is a deterministic permutation, knowledge of $C_1$ reveals $M_1$ as
$$M_1 = E_K^{-1}(C_1).$$
The adversary does not know $K$, but in the IND‑CPA game the challenger gives the adversary a challenge ciphertext $C^* = C^*_1\|C^*_2$ together with its tag $T^* = C^*_1$.
The adversary simply **outputs the guess** $b' = 0$ if $T^*$ equals the first block of the encryption of $M_0$, and $b'=1$ otherwise.  Because $T^*$ *is* that first block, the guess is always correct:
$$\Pr[b'=b]=1.$$
Hence the IND‑CPA advantage is
$$\operatorname{Adv}^{\text{IND‑CPA}} = \big|\Pr[b'=b]-1/2\big| = 1/2,$$
which is constant and therefore non‑negligible.

---

## 3. Summary of the failure

* **Key reuse** creates a structural identity between the CBC‑encryption output and the CBC‑MAC input.  In the restricted two‑block, zero‑IV setting the tag collapses to the first ciphertext block.
* This identity yields **(i)** a trivial forgery (integrity broken) and **(ii)** a leakage of the first ciphertext block (confidentiality broken).
* Both attacks succeed with probability 1 (or ½ in the IND‑CPA game, which is still non‑negligible), demonstrating that the EtM construction **does not** provide authenticated‑encryption security when the same symmetric key is used for encryption and for CBC‑MAC.

---

### Message space supported by the example
The attack works for the message space
$$\mathcal M = \{M_1\|M_2 \mid M_1,M_2 \in \{0,1\}^{128}\},$$
i.e. **all two‑block plaintexts** (no associated data, IV fixed to $0^{128}$).  The construction is insecure even on this very small, highly structured space, which is sufficient to refute the generic claim that EtM is always secure under key reuse.
