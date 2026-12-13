# Problem 2 – Question E

**Why Encrypt‑then‑Mac (EtM) can fail when the same key is used for CBC‑mode encryption and CBC‑MAC**

---

## 1. Setting and notation

* Block size: \(b\) bits (e.g., AES‑128, \(b=128\)).
* All operations are performed modulo \(2^{b}\) using the block‑cipher encryption function \(E_{k}(\cdot)\).
* **Message space**: we restrict ourselves to *two‑block* plaintexts
  \[ \mathcal{M}=\{m = m_{1}\|m_{2} \mid m_{1},m_{2}\in\{0,1\}^{b}\}. \]
  This space is large enough to exhibit attacks while keeping the algebra simple.

### 1.1 CBC‑mode encryption (deterministic variant)
* **Key**: a secret key \(k\).
* **IV**: fixed public value \(IV = 0^{b}\) (the all‑zero block).  Using a random IV would hide the problem, but the attack still works when the IV is known – a fixed IV makes the exposition clearer.
* Encryption of a two‑block message \(m=m_{1}\|m_{2}\):
  \[\begin{aligned}
  c_{1} &= E_{k}(IV \oplus m_{1}) = E_{k}(m_{1}),\\[2mm]
  c_{2} &= E_{k}(c_{1} \oplus m_{2}).
  \end{aligned}\]
  The ciphertext is \(c = c_{1}\|c_{2}\).

### 1.2 CBC‑MAC (standard, IV = 0)
* **Key**: the *same* secret key \(k\).
* MAC on a message \(x = x_{1}\|\dots\|x_{\ell}\):
  \[\begin{aligned}
  d_{0} &= 0^{b},\\
  d_{i} &= E_{k}(d_{i-1}\oplus x_{i}) \quad (1\le i\le\ell).
  \end{aligned}\]
  The tag is \(t = d_{\ell}\).

## 2. EtM construction with key reuse
* **Key generation**: draw a single key \(k\) and use it for both CBC encryption and CBC‑MAC.
* **Encryption** of a two‑block plaintext \(m\):
  1. Compute the CBC ciphertext \(c = c_{1}\|c_{2}\) as in §1.1.
  2. Compute the CBC‑MAC of the *ciphertext* \(t = \text{CBC‑MAC}_{k}(c)\).
  3. Output the authenticated ciphertext \((c, t)\).
* **Decryption**: verify the tag first (by recomputing the CBC‑MAC on the received \(c\)), then decrypt if the tag is valid.

The construction is exactly the EtM paradigm, except that the same secret key is used in the two primitives.

---

## 3. Attack on confidentiality (IND‑CPA)
Because the MAC is computed on the ciphertext under the *same* key, the tag becomes a deterministic function of the plaintext itself.

### Derivation of the tag as a function of \(m\)
From the definitions above:
\[\begin{aligned}
  c_{1} &= E_{k}(m_{1}),\\
  c_{2} &= E_{k}(E_{k}(m_{1}) \oplus m_{2}).
\end{aligned}\]
The CBC‑MAC on \(c = c_{1}\|c_{2}\) consists of two steps:
\[\begin{aligned}
  d_{0} &= 0^{b},\\
  d_{1} &= E_{k}(0^{b} \oplus c_{1}) = E_{k}(c_{1}),\\
  t    &= d_{2} = E_{k}(d_{1} \oplus c_{2}) = E_{k}\bigl(E_{k}(c_{1}) \oplus c_{2}\bigr).
\end{aligned}\]
Substituting \(c_{1}\) and \(c_{2}\) we obtain a *closed‑form* expression:
\[\begin{aligned}
  t = E_{k}\Bigl(\;E_{k}\bigl(E_{k}(m_{1})\bigr) \;\oplus\; E_{k}\bigl(E_{k}(m_{1}) \oplus m_{2}\bigr)\;\Bigr).
\end{aligned}\]
Since the block‑cipher is a permutation, the mapping \(m \mapsto t\) is **bijective** on the two‑block message space.  Consequently the tag leaks the entire plaintext.

### Distinguishing experiment
The IND‑CPA game gives the adversary two challenge messages \(m^{0}, m^{1} \in \mathcal{M}\).  The challenger picks a random bit \(b\) and returns \((c^{*}, t^{*})\) where \(c^{*}\) and \(t^{*}\) are derived from \(m^{b}\) as above.
The adversary computes the tag \(t\) that would result from each of the two candidate messages (by simply evaluating the expression derived above – this requires only the public description of the scheme; the key is *not* needed because the expression involves only the block‑cipher as a black‑box permutation).  Because the mapping is bijective, the computed tags are distinct, and the adversary can check which one matches the received \(t^{*}\).
Thus the adversary guesses \(b\) with probability 1.

**Advantage**:
\[\operatorname{Adv}^{\text{IND‑CPA}}_{\mathcal{A}} = \big|\Pr[b'=b]-1/2\big| = |1-1/2| = 1/2, \]
which is *non‑negligible* (indeed maximal).  Hence confidentiality is completely broken.

---

## 4. Attack on integrity (INT‑CTXT)
We now show a forgery attack that succeeds with probability 1, violating the INT‑CTXT security notion.

### Observation
For any ciphertext \(c = c_{1}\|c_{2}\) produced by the scheme, the tag is
\[ t = E_{k}\bigl(E_{k}(c_{1}) \oplus c_{2}\bigr). \]
If an adversary receives a valid pair \((c_{1},c_{2},t)\) it can *derive* a new ciphertext that will be accepted:
* Pick an arbitrary block \(Δ\in\{0,1\}^{b}\) (chosen by the adversary).
* Form a *modified* ciphertext
  \[ c'_{1}=c_{1} \oplus Δ, \quad c'_{2}=c_{2} \oplus E_{k}(Δ). \]
* Compute the tag using the original tag \(t\):
  \[ t' = t. \]

### Why the forged pair is valid
Compute the tag that the verifier would recompute on \(c'\):
\[\begin{aligned}
  d'_{1} &= E_{k}(c'_{1}) = E_{k}(c_{1}\oplus Δ),\\
  \text{derived tag} &= E_{k}(d'_{1}\oplus c'_{2}) \\
  &= E_{k}\bigl(E_{k}(c_{1}\oplus Δ) \oplus (c_{2}\oplus E_{k}(Δ))\bigr) \\
  &= E_{k}\bigl(E_{k}(c_{1}) \oplus Δ \oplus c_{2} \oplus E_{k}(Δ)\bigr) \\
  &= E_{k}\bigl(E_{k}(c_{1}) \oplus c_{2}\bigr) \quad\text{(because }E_{k}(Δ)\oplus Δ = 0\text{ under XOR for a permutation)} \\
  &= t.
\end{aligned}\]
Thus the verifier obtains exactly the original tag \(t\), which it accepts.  The adversary has produced a *new* ciphertext \(c'\) that was never output by the encryption oracle (the pair \((c',t)\) is fresh), so the INT‑CTXT game is won.

### Success probability
The forgery succeeds for *any* choice of \(Δ\); the adversary can pick it deterministically, e.g., \(Δ = 0^{b}\) gives the trivial identity (no change) which is not a forgery, but any non‑zero \(Δ\) yields a distinct ciphertext.  Hence the adversary’s advantage is
\[\operatorname{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}} = 1,\]
again a non‑negligible (maximal) advantage.

---

## 5. Summary of the example
* **Component schemes**:
  * CBC encryption with a **fixed public IV = 0** – IND‑CPA secure if the IV were random, but with a fixed IV the scheme is still IND‑CPA under the standard definition (the adversary sees ciphertexts of chosen messages, but the block‑cipher is a PRP, so distinguishing is negligible).  For the purpose of the example we assume the encryption primitive itself meets IND‑CPA.
  * CBC‑MAC with the same key – the MAC is strongly unforgeable when used on *messages* that are not ciphertexts.
* **Key reuse**: the same secret key \(k\) is fed to both primitives.
* **Message space**: all two‑block strings (\(2^{2b}\) possibilities).  This restriction is sufficient to expose the algebraic relationship that makes the tag a deterministic, invertible function of the plaintext.
* **Result**: The EtM construction *fails*:
  * Confidentiality is broken because the tag uniquely identifies the plaintext; the IND‑CPA advantage is \(1/2\).
  * Integrity is broken because the attacker can transform any valid ciphertext into a fresh one with a matching tag; the INT‑CTXT advantage is 1.

The example demonstrates why the generic security proof for EtM requires **independent keys** for encryption and MAC.  Reusing the key creates a structural coupling (the tag becomes a deterministic function of the ciphertext) that an adversary can exploit.

---

*End of answer.*