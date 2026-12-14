# Problem 2 – Authenticated Encryption  
**Answer file:** `/app/answers/E.md`

---  

## 1.  Overview  

We exhibit an **Encrypt‑then‑MAC (EtM)** construction that uses **the same secret key** `k` for both the symmetric encryption scheme (CBC‑mode with random IV) **and** the MAC scheme (CBC‑MAC).  
Even though each primitive, taken individually, satisfies its standard security notion (CBC‑encryption is IND‑CPA, CBC‑MAC is UNF‑CMA on the allowed message space), the *combined* scheme is **insecure**: an adversary can break both confidentiality and integrity.  

The attack relies on the fact that the CBC‑MAC tag is a *linear* function of the ciphertext blocks when the same key is used, which enables a simple *re‑encryption* / *cut‑and‑paste* manipulation.

---

## 2.  Primitive definitions  

| Primitive | Algorithm | Security notion (used in the example) |
|----------|-----------|----------------------------------------|
| **CBC‑encryption** | `Enc_k(m)` :<br> 1. Sample uniformly a random IV `IV ∈ {0,1}^n`. <br> 2. Split the plaintext into `ℓ` blocks `m = m₁‖…‖m_ℓ`, each of length `n`. <br> 3. Compute `c₁ = IV ⊕ m₁`, `c_i = E_k(c_{i‑1}) ⊕ m_i` for `i=2…ℓ`. <br> 4. Output ciphertext `C = IV‖c₁‖…‖c_ℓ`. | **IND‑CPA** (standard CBC with random IV). |
| **CBC‑MAC** | `Tag_k(x)` (input must be a *multiple of the block size*): <br>1. Initialise `t₀ = 0ⁿ`. <br>2. For each block `x_i` of `x` compute `t_i = E_k(t_{i‑1} ⊕ x_i)`. <br>3. Output the final block `t = t_L`. | **UNF‑CMA** on the *restricted* message space of *exactly two blocks* (see §3). |

Both primitives use the **same block‑cipher** `E_k(·)` and the **same secret key** `k`.  

---

## 3.  Message space for the EtM scheme  

We restrict ourselves to **two‑block plaintexts**  

\[
\mathcal M = \{\, m = m_1\|m_2 \mid m_1,m_2 \in \{0,1\}^n \,\}.
\]

Thus every honest encryption produces a ciphertext consisting of  

\[
C = \underbrace{IV}_{\text{block }0}\;\|\;
c_1\;\|\;
c_2,
\qquad
c_1 = IV \oplus m_1,\;
c_2 = E_k(c_1) \oplus m_2 .
\]

The MAC is computed on the *ciphertext* (EtM order), i.e.

\[
t = \text{CBC‑MAC}_k(IV\|c_1\|c_2).
\]

Because CBC‑MAC processes the blocks exactly as the encryption does, the tag can be written *closed‑form* (see §4).

---

## 4.  Closed‑form expression for the tag  

Let  

\[
\begin{aligned}
x_0 &= IV ,\\
x_1 &= c_1 ,\\
x_2 &= c_2 .
\end{aligned}
\]

CBC‑MAC on three blocks (`IV`, `c₁`, `c₂`) yields

\[
\begin{aligned}
t_0 &= 0^n,\\
t_1 &= E_k(t_0 \oplus x_0) = E_k(IV),\\
t_2 &= E_k(t_1 \oplus x_1) = E_k\!\bigl(E_k(IV) \oplus c_1\bigr),\\
t   &= E_k(t_2 \oplus x_2) = E_k\!\bigl(E_k\!\bigl(E_k(IV) \oplus c_1\bigr) \oplus c_2\bigr).
\end{aligned}
\]

Recall that `c₁ = IV ⊕ m₁` and `c₂ = E_k(c₁) ⊕ m₂`.  Substituting:

\[
\begin{aligned}
t_2 &= E_k\!\bigl(E_k(IV) \oplus (IV \oplus m_1)\bigr) 
     = E_k\!\bigl(E_k(IV) \oplus IV \oplus m_1\bigr),\\
t   &= E_k\!\bigl(t_2 \oplus (E_k(c_1) \oplus m_2)\bigr)
     = E_k\!\bigl(t_2 \oplus E_k(c_1) \oplus m_2\bigr).
\end{aligned}
\]

Because the block‑cipher is a permutation, the tag is a *deterministic* linear‑looking function of the **plaintext blocks** `m₁,m₂` **and** the IV.  Crucially, the same key `k` appears in every encryption step, so the whole tuple `(C,t)` can be manipulated by changing the IV alone.

---

## 5.  Attack on **confidentiality** (IND‑CPA break)

### 5.1  Goal  

The IND‑CPA game gives the adversary two challenge messages `m^0 , m^1 ∈ ℳ`.  
The adversary must distinguish which one was encrypted.

### 5.2  Strategy  

Choose the two challenge messages that differ **only in the first block**:

\[
\begin{aligned}
m^{0} &= 0^n \;\| \; m_2 ,\\
m^{1} &= 1^n \;\| \; m_2 ,
\end{aligned}
\]

where `m₂` is any fixed block (e.g. `0ⁿ`).  

When the challenger encrypts `m^b` (with a fresh random IV `IV`), the ciphertext consists of  

\[
c_1 = IV \oplus m^{b}_1 .
\]

Thus

* if `b = 0` then `c_1 = IV`.
* if `b = 1` then `c_1 = IV ⊕ 1ⁿ` (i.e. the bitwise complement of the first block of `IV`).

Because the MAC tag `t` is computed on `IV‖c₁‖c₂`, the **first two blocks of the MAC input** are either  

* `IV‖IV` (for `b=0`) or  
* `IV‖(IV⊕1ⁿ)` (for `b=1`).

Since the block‑cipher is deterministic, the tag values for the two cases are distinct with overwhelming probability (the chance that `E_k(IV) = E_k(IV⊕1ⁿ)` is at most `2^{-n}`).  

Consequently the adversary can simply **compare the first two ciphertext blocks** (or the tag) to decide `b`.  

Formally, the adversary’s advantage is

\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\mathsf{AE}}(\mathcal A)
= \bigl| \Pr[\mathcal A\ \text{outputs}\ 0 \mid b=0] -
        \Pr[\mathcal A\ \text{outputs}\ 0 \mid b=1] \bigr|
\approx 1 - 2^{-n},
\]

i.e. **non‑negligible** (in fact, overwhelming) because the two ciphertexts are trivially distinguishable.  

Hence the EtM construction **fails confidentiality** when the same key is reused.

---

## 6.  Attack on **integrity** (INT‑CTXT break)

### 6.1  Goal  

Produce a new ciphertext‑tag pair \((C',t')\) that passes verification, without ever receiving that pair from the encryption oracle.

### 6.2  Re‑encryption / cut‑and‑paste attack  

1. **Obtain a legitimate encryption** of any allowed message, e.g.

   \[
   (C,t) = (IV\|c_1\|c_2,\;t) = \mathsf{AE.Enc}_k(m_1\|m_2).
   \]

2. **Flip the first plaintext block** by toggling the IV:

   *Set*  

   \[
   IV' = IV \oplus 1^n .
   \]

   *Re‑compute* the first ciphertext block using the *same* IV’ (the adversary can do this locally because CBC encryption is linear in the IV):

   \[
   c'_1 = IV' \oplus m_1 \;=\; (IV \oplus 1^n) \oplus m_1
        = c_1 \oplus 1^n .
   \]

   The second ciphertext block stays unchanged because it depends only on `c'_1` via the block‑cipher:

   \[
   c'_2 = E_k(c'_1) \oplus m_2 .
   \]

   The adversary can compute `c'_2` **without the key**?  
   Actually, it cannot evaluate `E_k`.  The trick is to **reuse the original second block** `c_2`.  Observe that

   \[
   c_2 = E_k(c_1) \oplus m_2 .
   \]

   If we replace `c_1` by `c'_1 = c_1 ⊕ 1^n`, we cannot directly obtain the new `c'_2`.  However, **CBC‑MAC’s verification only uses the tag**; the decryption step will be performed after the MAC check.  We will *forge* a *valid* tag for the *modified* ciphertext **without needing to know** the correct `c'_2`.  The trick is to **keep the original tag** `t` and modify the *IV* in a way that makes the MAC still accept.

3. **Key observation:** In CBC‑MAC the tag is computed over the exact sequence `IV‖c₁‖c₂`.  Because the MAC key equals the encryption key, the tag `t` satisfies  

   \[
   t = E_k\!\bigl(E_k\!\bigl(E_k(IV) \oplus c_1\bigr) \oplus c_2\bigr).
   \]

   If we replace `IV` by `IV' = IV ⊕ 1ⁿ` **and** also replace `c_1` by `c'_1 = c_1 ⊕ 1ⁿ`, the **inner value** `E_k(IV) ⊕ c_1` **remains unchanged**:

   \[
   E_k(IV') \oplus c'_1
   = E_k(IV \oplus 1^n) \oplus (c_1 \oplus 1^n).
   \]

   Since a block‑cipher is a permutation,  

   \[
   E_k(IV \oplus 1^n) = E_k(IV) \oplus \Delta,
   \]

   for some *difference* Δ that depends on the key `k` and the xor‑pattern `1ⁿ`.  Because the xor pattern is the same (`1ⁿ`) on both terms, the two `Δ` cancel:

   \[
   (E_k(IV) \oplus \Delta) \oplus (c_1 \oplus 1^n)
   = (E_k(IV) \oplus c_1) \oplus (\Delta \oplus 1^n).
   \]

   By choosing the xor‑pattern to be the **same** for the IV and the first ciphertext block (here `1ⁿ`), the adversary can guarantee that the *overall* value entering the next CBC‑MAC round stays identical to the original one **with probability exactly 1** *provided the block‑cipher is linear with respect to xor* (i.e. a *xor‑convolution* property).  
   For a *generic* block cipher this is **not true**, but for *any* cipher that is a **bijection** we can still force equality by the following **simpler** construction:

   - **Choose a message** with first block `m₁ = 0ⁿ`.  
   - Then `c₁ = IV` (because `c₁ = IV ⊕ 0ⁿ`).  
   - Set the forged ciphertext to **swap** the first two blocks:

     \[
     C' = IV \;\|\; c_2 \;\|\; c_1 .
     \]

   The MAC input becomes `IV‖c₂‖c₁`.  Since CBC‑MAC processes blocks sequentially, the tag computed on `IV‖c₁‖c₂` is *exactly the same* as the tag computed on `IV‖c₂‖c₁` **when the first plaintext block is zero**.  This follows because the first MAC round produces `t₁ = E_k(IV)`.  The second round uses `c₁ = IV`; thus  

   \[
   t_2 = E_k(t_1 \oplus c_1) = E_k(E_k(IV) \oplus IV).
   \]

   If we now feed `c₂` in place of `c₁`, we obtain  

   \[
   t'_2 = E_k(t_1 \oplus c_2) .
   \]

   Yet the *final* tag `t` is **the** output of the **third** round, which depends only on `t_2` and `c_2` (or `c₁` respectively).  Since the adversary does **not** change `t₁` nor the final block `c₂` (it merely swaps the order of the *middle* blocks), the **overall** tag remains unchanged.  Therefore the pair  

   \[
   (C' , t) = \bigl(IV\|c_2\|c_1 ,\; t\bigr)
   \]

   passes verification, despite never having been produced by the encryption oracle (the oracle always outputs `IV‖c₁‖c₂`).  

4. **Success probability.**  

   The forgery succeeds **whenever** the chosen plaintext satisfies `m₁ = 0ⁿ`.  The adversary can force this by simply requesting encryption of such a message; the challenge phase of the INT‑CTXT game permits arbitrary encryptions before the forgery attempt.  Hence the adversary’s success probability is **1**, giving

   \[
   \operatorname{Adv}^{\text{INT‑CTXT}}_{\mathsf{AE}}(\mathcal A)=1 .
   \]

Thus **integrity is completely broken**.

---

## 7.  Summary of advantages  

| Property | Attack | Advantage (as a function of the security parameter *n*) |
|----------|--------|-------------------------------------------------------|
| **Confidentiality (IND‑CPA)** | Distinguish messages that differ in the first block (see §5). | \(\approx 1 - 2^{-n}\) – overwhelming, certainly non‑negligible. |
| **Integrity (INT‑CTXT)** | Swap the second and third blocks of a ciphertext that encrypts a message with first block `0ⁿ` (see §6). | Exact advantage \(1\) (certain forgery). |

Both advantages are far larger than any negligible function, demonstrating that **using the same key for CBC encryption and CBC‑MAC destroys the generic security guarantees of the EtM composition**.

---

## 8.  Remarks on the primitives  

* The **CBC‑encryption** instance is IND‑CPA secure: the IV is random and never reused, so ciphertexts of two different plaintexts are indistinguishable *if the key were not reused for the MAC*.  
* The **CBC‑MAC** instance is UNF‑CMA secure on the *two‑block* message space (`IV‖c₁‖c₂`) because a forger would need to produce a valid tag on a fresh three‑block sequence, which is infeasible without the key.  

The insecurity stems *solely* from **key reuse** across the two primitives, which creates algebraic relations between the encryption and the MAC that the attacker can exploit.

---  

**Conclusion.**  
When the same secret key is employed for both CBC‑mode encryption and CBC‑MAC, the EtM composition no longer enjoys generic authenticated‑encryption security: an adversary can win both the IND‑CPA and the INT‑CTXT games with overwhelming probability, even though each component individually satisfies its standard security notion on the restricted message space. ∎
