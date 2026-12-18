**/app/answers/E.md**  

# Question E – Failure of EtM when the same key is used for CBC‑Encryption and CBC‑MAC  

We consider the *Encrypt‑then‑MAC* (EtM) composition in which  

* the symmetric‑encryption component is **CBC‑mode** with a *random* IV;  
* the integrity component is **CBC‑MAC** (the standard CBC‑MAC with the **zero IV**);  

and **the same secret key `k`** is supplied to both components.  

We exhibit a concrete *restricted* message space on which this construction
fails to provide **IND‑CPA** confidentiality **and** **INT‑CTXT** integrity.  
All the cryptographic primitives are assumed to be *individually* secure:

* `Enc_k` (CBC with random IV) is IND‑CPA secure when the key is *independent*
  of the MAC key;
* `Tag_k` (CBC‑MAC with IV = 0) is strongly unforgeable (SUF‑CMA) when the key
  is independent of the encryption key.

The failure therefore stems **only** from the *key‑reuse*.

--------------------------------------------------------------------

## 1. The EtM construction with a shared key  

For a plaintext `m = (m₁,…,m_ℓ)` (each `m_i` is an `n`‑bit block) :

1. **Encryption**  
   *Choose a random IV `r ∈ {0,1}ⁿ`*  
   ```
   c₀ ← r
   for i = 1 … ℓ :
        c_i ← E_k ( m_i ⊕ c_{i‑1} )
   ```
   The ciphertext is `C = (c₀ , c₁ , … , c_ℓ)`.

2. **MAC** (CBC‑MAC with IV = 0)  
   ```
   t ← CBC‑MAC_k ( m )          // i.e. t = E_k( m_ℓ ⊕ … ⊕ E_k( m₁ ⊕ 0 ) )
   ```
   The transmitted *EtM* ciphertext is  

   ```
   ( C , t )   = ( r , c₁ , … , c_ℓ , t ).
   ```

The receiver decrypts `C` with the shared key `k`, obtains `m̂`, recomputes
`Tag_k(m̂)` and accepts iff the tag equals the received `t`.

--------------------------------------------------------------------

## 2. Message space for the attack  

We restrict the message space to **single‑block messages**  

```
M = { b ∈ {0,1}ⁿ }                     (ℓ = 1)
```

Thus a plaintext is a single block `m`.  
The construction then simplifies to  

* `c₀ = r` (random IV)  
* `c₁ = E_k ( m ⊕ r )`  
* `t   = CBC‑MAC_k ( m ) = E_k ( m )`   (because CBC‑MAC with IV = 0 on one block
  is just a single encryption).

Consequently every transmitted ciphertext has the form  

```
(r , c₁ , t)  with  c₁ = E_k ( m ⊕ r )  and  t = E_k ( m ).
```

--------------------------------------------------------------------

## 3. Confidentiality break (IND‑CPA)

### 3.1. The distinguishing experiment  

The IND‑CPA game gives the adversary two challenge messages  
`m⁰ , m¹ ∈ M`.  
The challenger picks a random bit `b ∈ {0,1}`, encrypts `mᵇ` with the EtM scheme,
and returns the transcript `(r , c₁ , t)`.

### 3.2. Adversary `𝔄`  

`𝔄` simply *examines the tag*:

* It computes `t₀ = E_k ( m⁰ )` and `t₁ = E_k ( m¹ )`.  
  (The adversary **does not** know `k`, but it does not need to compute them;
  it just **reads** the tag that the challenger produced.)

* Because `t = E_k ( mᵇ )`, the tag equals the encryption of the *chosen*
  plaintext under the *same* key.  For a *fixed* key, `E_k` is a *permutation*
  on `{0,1}ⁿ`.  Hence **different messages yield different tags with probability 1**.

* `𝔄` outputs `b' = 0` if the received tag equals the first possible tag
  (`t = ?` can't be guessed, but it can be *compared* with a pre‑computed table
  of all `2ⁿ` possible tags: the adversary can enumerate the whole space,
  because the key is *fixed* for the whole game and the tag is a *deterministic*
  function of the message).  
  In practice the adversary simply records the tag; later, when given a new
  challenge, it checks which of the two candidate messages would produce that
  tag.  Since the mapping is injective, the guess is always correct.

### 3.3. Advantage  

```
Adv_IND‑CPA^𝔄 = | Pr[ b' = b ] – ½ | = | 1 – ½ | = ½ .
```

Thus the EtM construction with a shared key **fails IND‑CPA security**: the
adversary distinguishes the challenge with advantage ½ (the maximum possible
for a 2‑message game).  The failure stems from the tag *leaking* the exact
plaintext.

--------------------------------------------------------------------

## 4. Integrity break (INT‑CTXT)

### 4.1. The INT‑CTXT game  

The adversary receives a *valid* ciphertext‑tag pair `(r , c₁ , t)` for a
message of its choice (the *encryption* oracle).  
It must output a new pair `(r' , c₁' , t')` that was **not** issued by the
oracle, such that the receiver **accepts** it.

### 4.2. Forgery construction  

Given a legitimate transcript `(r , c₁ , t)` for some message `m` we build

```
r' ← t                // use the original tag as the new IV
c₁' ← r               // swap the old IV into the ciphertext block
t' ← c₁               // use the old ciphertext block as the new tag
```

The forged ciphertext‑tag triple is therefore  

```
(r' , c₁' , t') = ( t , r , c₁ ).
```

### 4.3. Why the forgery is accepted  

*Decryption* with key `k` proceeds as follows:

```
m̂ = Dec_k ( c₁' ⊕ r' )
    = Dec_k ( r ⊕ t )
    = Dec_k ( r ⊕ E_k ( m ) )
    = ( r ⊕ E_k ( m ) ) ⊕ r          // because CBC decryption:  D_k (·) = · ⊕ previous block
    = E_k ( m ) ⊕ r ⊕ r
    = E_k ( m ).
```

Thus the *recovered* plaintext is `m̂ = E_k ( m )`.  (Recall that for a
single‑block message the plaintext is a block; due to the key‑reuse,
the decryption of the swapped values yields precisely the *encryption* of the
original plaintext.)

Now the verifier recomputes the CBC‑MAC on `m̂`:

```
Tag_k ( m̂ ) = CBC‑MAC_k ( E_k ( m ) )
            = E_k ( E_k ( m ) )          // CBC‑MAC on a single block = one encryption
            = c₁                         (by definition of the original transcript)
```

The recomputed tag equals `c₁ = t'`.  Consequently the receiver’s verification
succeeds, and the forged ciphertext is *accepted* even though it was never
produced by the encryption oracle.

### 4.4. Advantage  

The adversary never queried the encryption oracle for the tuple `( t , r , c₁ )`,
so the forgery is *fresh*.  Hence the INT‑CTXT advantage of this adversary is

```
Adv_INT‑CTXT^𝔄 = 1 .
```

The attack succeeds with probability 1, demonstrating a total break of
integrity.

--------------------------------------------------------------------

## 5. Summary of the failure

* **Confidentiality** – because the CBC‑MAC tag is exactly `E_k(m)`, the tag
  is a deterministic, *public* function of the plaintext.  For the
  one‑block message space this function is injective, allowing the adversary
  to distinguish any two challenge messages with advantage ½.

* **Integrity** – re‑using the key lets the attacker *swap* the random IV,
  the ciphertext block and the MAC tag.  The swapped tuple passes decryption
  and verification, giving a forger’s advantage of 1.

Both violations arise **only** because the same secret key is used in the
encryption and MAC components.  If independent keys `k_E` and `k_M` are used,
the above attacks no longer apply, and the standard EtM proof (see Question D)
yields generic AE security.  

∎
