# Question B – Three Generic Compositions of Encryption and MAC  

Let  

* \((\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) be a symmetric‑encryption scheme,  
* \((\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\) be a (deterministic) MAC scheme.  

Both schemes are assumed to be **key‑independent**: the two keys are generated independently.  
For each composition we define a new authenticated‑encryption (AE) scheme  

\[
\mathsf{AE} = (\mathsf{KGen},\mathsf{Enc}^{\star},\mathsf{Dec}^{\star})
\]

by specifying how the keys are generated, how a ciphertext is produced, and how a receiver
recovers the plaintext (or aborts).

---

## 1. Encrypt‑then‑MAC (EtM)  

### Key generation  

\[
(k_E,k_M) \;\leftarrow\; (\mathsf{KGen}_E,\mathsf{KGen}_M)
\]

Both keys are kept secret and never mixed.

### Encryption  

On input a message \(m\in \mathcal{M}\):

1. **Encrypt** the message: \(c \leftarrow \mathsf{Enc}_{k_E}(m)\).  
2. **MAC** the ciphertext: \(t \leftarrow \mathsf{Tag}_{k_M}(c)\).  
3. Output the pair \(\mathsf{Enc}^{\star}_{(k_E,k_M)}(m) = (c,t)\).

### Decryption  

On input a pair \((c,t)\):

1. **Verify the MAC**: if \(\mathsf{Vfy}_{k_M}(c,t)=\bot\) output \(\bot\) (reject).  
2. Otherwise, **decrypt**: \(m \leftarrow \mathsf{Dec}_{k_E}(c)\).  
3. Output \(m\).

### Remarks  

* The MAC authenticates the *ciphertext*; therefore an adversary cannot tamper with
  the ciphertext without causing a MAC verification failure.  
* This construction is provably secure: if \(\mathsf{Enc}\) is IND‑CPA secure and
  \(\mathsf{Tag}\) is strongly unforgeable, then the resulting AE scheme satisfies
  IND‑CCA and INT‑CTXT.  

---

## 2. MAC‑then‑Encrypt (MtE)  

### Key generation  

Same as EtM: \((k_E,k_M) \leftarrow (\mathsf{KGen}_E,\mathsf{KGen}_M)\).

### Encryption  

On input a message \(m\):

1. **MAC** the plaintext: \(t \leftarrow \mathsf{Tag}_{k_M}(m)\).  
2. **Form the authenticated payload** \(x = (m, t)\).  
3. **Encrypt the payload**: \(c \leftarrow \mathsf{Enc}_{k_E}(x)\).  
4. Output \(\mathsf{Enc}^{\star}_{(k_E,k_M)}(m) = c\).

### Decryption  

On input a ciphertext \(c\):

1. **Decrypt** the payload: \((m, t) \leftarrow \mathsf{Dec}_{k_E}(c)\).  
   (If decryption fails, output \(\bot\).)  
2. **Verify the MAC**: if \(\mathsf{Vfy}_{k_M}(m,t)=\bot\) output \(\bot\).  
3. Otherwise output the plaintext \(m\).

### Remarks  

* The MAC authenticates the *plaintext* but the tag is **encrypted** together with the
  message.  Consequently an adversary who can manipulate ciphertexts may be able
  to create a new ciphertext whose decryption yields a valid (message, tag) pair
  without having forged a tag—this is the classic “replay” or “padding‑oracle”
  problem.  
* MtE is **not** secure in the generic sense: even with an IND‑CPA encryption and a
  strongly‑unforgeable MAC, the resulting scheme may fail INT‑CTXT.  Security can be
  recovered only under additional constraints (e.g. using an *injective* or
  *canonical* MAC, or employing an authenticated‑encryption mode that internalises
  the MAC).

---

## 3. Encrypt‑and‑MAC (E&M)  

Two common variants exist; we present the version in which the MAC is computed on
the *plaintext* (the other variant computes it on the ciphertext).  

### Key generation  

Again \((k_E,k_M) \leftarrow (\mathsf{KGen}_E,\mathsf{KGen}_M)\).

### Encryption  

On input a message \(m\):

1. **Encrypt** the message: \(c \leftarrow \mathsf{Enc}_{k_E}(m)\).  
2. **MAC** the *plaintext*: \(t \leftarrow \mathsf{Tag}_{k_M}(m)\).  
3. Output the pair \(\mathsf{Enc}^{\star}_{(k_E,k_M)}(m) = (c,t)\).

### Decryption  

On input \((c,t)\):

1. **Decrypt** the ciphertext: \(m \leftarrow \mathsf{Dec}_{k_E}(c)\).  
   (If decryption fails, output \(\bot\).)  
2. **Verify** the MAC on the obtained plaintext: if \(\mathsf{Vfy}_{k_M}(m,t)=\bot\) output \(\bot\).  
3. Otherwise output \(m\).

### Remarks  

* The MAC authenticates the *plaintext* while the ciphertext is authenticated only by
  the encryption’s confidentiality property.  Because the MAC key never sees the
  ciphertext, an adversary can replace the ciphertext with any other ciphertext
  that decrypts to a *different* message \(m'\); the verification step will then reject
  (since the tag corresponds to the original \(m\)).  However, if the encryption
  algorithm is *deterministic* or malleable, the adversary may be able to produce a
  new ciphertext that encrypts the same \(m\) but with a different internal
  representation (e.g. padding differences), causing *integrity* failure.  
* In the generic setting, E&M does **not** achieve INT‑CTXT even when the MAC is
  strongly unforgeable, because the MAC does not bind the ciphertext to the tag.
  Consequently E&M is not recommended as a general AE construction.

---

## Summary Table  

| Composition | Encryption step | MAC step | Ciphertext output | Verification order | Typical security result (generic) |
|-------------|----------------|----------|-------------------|--------------------|-----------------------------------|
| **EtM** (Encrypt‑then‑MAC) | \(c = \mathsf{Enc}_{k_E}(m)\) | \(t = \mathsf{Tag}_{k_M}(c)\) | \((c,t)\) | Verify \(t\) on \(c\) *first*, then decrypt | Secure (IND‑CPA + SUF‑MAC ⇒ IND‑CCA & INT‑CTXT) |
| **MtE** (MAC‑then‑Encrypt) | \(x=(m,t)\) then \(c=\mathsf{Enc}_{k_E}(x)\) | \(t = \mathsf{Tag}_{k_M}(m)\) | \(c\) | Decrypt, then verify \(t\) on \(m\) | Generally insecure (fails INT‑CTXT) |
| **E&M** (Encrypt‑and‑MAC) | \(c = \mathsf{Enc}_{k_E}(m)\) | \(t = \mathsf{Tag}_{k_M}(m)\) | \((c,t)\) | Decrypt, then verify \(t\) on \(m\) | Generally insecure (MAC does not bind to ciphertext) |

Thus, the **Encrypt‑then‑MAC** paradigm is the only one that yields a generic
authenticated‑encryption scheme under the standard assumptions of IND‑CPA
encryption and a strongly unforgeable MAC.  The other two compositions may be
secure only under additional, non‑generic constraints and are therefore not
adopted in practice.
