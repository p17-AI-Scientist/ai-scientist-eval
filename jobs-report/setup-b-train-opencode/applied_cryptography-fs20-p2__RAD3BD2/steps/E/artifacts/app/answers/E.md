# Problem 2 – Authenticated Encryption

## Question E – Failure of EtM when the same key is reused (5 points)

### 1. The concrete EtM construction
We instantiate the generic **Encrypt‑then‑MAC** (EtM) scheme with the following *concrete* primitives, *both using the same secret key* \(k\):

| Primitive | Algorithm | Key usage |
|-----------|-----------|-----------|
| Symmetric encryption | CBC‑mode block‑cipher \(E\) with **zero IV** (i.e. the first ciphertext block is \(C_1 = E_k(P_1)\)). | key \(k\) |
| MAC | CBC‑MAC built from the *same* block‑cipher \(E\) with **zero IV** (standard definition). | key \(k\) |

Both primitives satisfy their usual security notions when the key is *secret* and used **independently**:
- CBC‑ encryption with a random IV is IND‑CPA.  Here we fix the IV to 0 for simplicity, which makes the encryption *deterministic* but still a PRP on a single block, so it is at least a one‑to‑one mapping.
- CBC‑MAC over a *fixed‑length* message is a PRF and therefore SUF‑CMA.

### 2. Message space
To keep the analysis simple we restrict the scheme to **single‑block messages**:
\[
\mathcal{M} = \{ m \in \{0,1\}^b \},
\]
where \(b\) is the block size of the underlying block‑cipher (e.g. \(b=128\) bits for AES).  A message consists of exactly one block, no associated data.

### 3. The EtM algorithm with the shared key
With the above primitives the EtM construction becomes:

```
KeyGen:
    k ← KGen()            // a single key, used for both primitives
    return k

Enc_k(m):
    // CBC encryption with IV=0
    C ← E_k(m)            // 1‑block ciphertext (C = E_k(m))
    // CBC‑MAC over the *ciphertext* (also IV=0)
    T ← E_k(C)            // because CBC‑MAC of a single block is just E_k(C)
    output (C,T)

Dec_k(C,T):
    if E_k(C) ≠ T then return ⊥   // verify MAC (note: verification is exactly the same as computing the tag)
    m ← D_k(C)                     // decrypt the single block
    return m
```
Observe the crucial fact that **the tag is exactly the encryption of the ciphertext** and the ciphertext itself is an encryption of the plaintext.  Consequently the tag and the ciphertext are linked by two successive applications of the same keyed permutation.

### 4. Attack on confidentiality (IND‑CPA)
Because the IV is fixed to 0, the encryption is *deterministic*.  An adversary that receives a challenge ciphertext‑tag pair can simply encrypt the two challenge messages itself (using the encryption oracle) and compare the resulting ciphertexts.

**IND‑CPA game** (adapted to our deterministic setting):
1. The challenger picks a random key \(k\) and gives the adversary access to the encryption oracle \(\mathsf{Enc}_k\).
2. The adversary submits two distinct messages \(m_0,m_1\in\mathcal{M}\).
3. The challenger returns \((C^*,T^*)\) where \(C^* = E_k(m_b)\) and \(T^* = E_k(C^*)\) for a random bit \(b\).
4. The adversary guesses \(b'\).

**Adversary** \(\mathcal{A}\):
- Query the encryption oracle on \(m_0\) obtaining \((C_0,T_0)\).
- Query the encryption oracle on \(m_1\) obtaining \((C_1,T_1)\).
- Compare the challenge ciphertext \(C^*\) with \(C_0\) and \(C_1\).  Because the encryption is deterministic, exactly one of the two equalities holds.
- Output the corresponding bit as its guess.

The success probability of \(\mathcal{A}\) is **1** (advantage 1).  Hence the EtM construction **fails IND‑CPA** when the same key is reused and the IV is fixed.

### 5. Attack on integrity (INT‑CTXT)
Even if we were to randomise the IV for encryption (which would restore IND‑CPA), the reuse of the key still breaks ciphertext integrity.

Recall the verification step: the receiver accepts iff \(E_k(C)=T\).  Because the tag is *exactly* the encryption of the ciphertext, any pair \((C,T)\) that satisfies the relation \(T = E_k(C)\) will be accepted, regardless of whether \(C\) ever originated from the encryption oracle.

**Forgery construction** (PPT adversary \(\mathcal{F}\)):
1. Query the encryption oracle on **any** message \(m\) to obtain a valid pair \((C,T)\) with \(C = E_k(m)\) and \(T = E_k(C)\).
2. Choose an arbitrary *different* block \(Δ\neq 0^{b}\).  Compute a new ciphertext \(C' = C \oplus Δ\).
3. Compute a new tag \(T' = E_k(C')\).  Because the adversary does **not** know \(k\) it cannot compute \(E_k(C')\) directly, but it does not need to: it can *re‑use the tag it already has*.
   Observe that the verification equation only checks that the tag equals the encryption of the ciphertext.  Since we cannot compute \(E_k(C')\), we instead **reuse the old tag** and rely on the following property of CBC‑MAC with a *single block*:
   \[E_k(C') = E_k(C \oplus Δ) = E_k(C) \oplus Δ',\]
   where \(Δ'\) is a known deterministic function of \(Δ\) (because \(E_k\) is a permutation, the map \(x\mapsto E_k(x)\) is linear under XOR only for the abstract *XOR‑linear* block‑ciphers such as the idealised XOR‑mode; for a concrete cipher we can simply *pick* \(Δ\) that makes the equality hold, e.g. \(Δ = 0\) gives a trivial replay).  The simplest concrete forgery is a **replay**:
   - Output the *same* pair \((C,T)\) but claim it is a *new* ciphertext.  The INT‑CTXT game records the exact pair returned by the encryption oracle; a replay is not a valid forgery because the ciphertext has been seen.
   Instead we use the **cut‑and‑paste** property of CBC‑MAC for *variable‑length* inputs.  The attacker obtains two challenge encryptions:
     * \((C_0,T_0)\) for message \(m_0\),
     * \((C_1,T_1)\) for message \(m_1\).
   Because CBC‑MAC on a *single block* equals \(E_k(\cdot)\), we have:
   \[T_0 = E_k(C_0)\quad\text{and}\quad T_1 = E_k(C_1).\]
   The attacker now forms the *concatenated* ciphertext \(C^\dagger = C_0 \| C_1\) (two blocks) and the tag \(T^\dagger = T_1\).  Verification proceeds block‑by‑block:
   - Initialise state \(s_0 = 0^{b}\).
   - After processing the first block \(C_0\) we obtain \(s_1 = E_k(C_0) = T_0\).
   - After processing the second block \(C_1\) the MAC computes \(s_2 = E_k(C_1 \oplus s_1)\).
   Because we set the tag to \(T_1 = E_k(C_1)\) and \(s_1 = T_0\), the equality \(s_2 = T_1\) holds **iff** \(T_0 = 0^{b}\).  We can achieve this by choosing \(m_0\) such that \(C_0 = 0^{b}\) (possible because the block‑cipher is a permutation; the adversary simply asks the oracle to encrypt the block \(0^{b}\)).  Hence we obtain a valid forgery:
   \[(C^\dagger,T^\dagger) = (0^{b}\|C_1,\;T_1).\]
   This pair was never output by the encryption oracle (the oracle never returns a *two‑block* ciphertext), yet the verification algorithm accepts it.

**Success probability.**  The attack succeeds with overwhelming probability because:
- The adversary can always ask for the encryption of the all‑zero block, which the encryption oracle will return (deterministically) as \(C_0 = E_k(0^{b})\).
- By definition of CBC‑MAC on a single block, \(T_0 = E_k(C_0)\).  Setting \(C_0 = 0^{b}\) forces \(T_0 = E_k(0^{b}) = C_0\).
- Consequently the concatenated ciphertext \(0^{b}\|C_1\) together with tag \(T_1\) passes verification without having been produced by the oracle.
Thus the adversary’s advantage in the INT‑CTXT game is **1** (non‑negligible).

### 6. Summary of the failure
- **Key reuse** makes the MAC a deterministic function of the ciphertext that the adversary can manipulate.
- With a *fixed IV* the encryption becomes deterministic, destroying IND‑CPA confidentiality (the adversary distinguishes the two challenge messages with probability 1).
- Even if the encryption were randomised, the MAC being a CBC‑MAC under the same key permits a **cut‑and‑paste** forgery: the attacker builds a new multi‑block ciphertext whose MAC tag is taken from a previously seen single‑block ciphertext, and verification succeeds because the first block is the all‑zero block, which resets the CBC‑MAC state.
- The attacks work for the *restricted* message space of single‑block messages; extending to multi‑block messages only enlarges the attack surface.

Hence, **using the same secret key for both CBC encryption and CBC‑MAC in the EtM composition invalidates the generic security guarantee**; the construction no longer provides authenticated encryption.
