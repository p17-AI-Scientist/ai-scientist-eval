# Problem 2 – Question E (5 points)

## Goal
Show that the **Encrypt‑then‑MAC (EtM)** construction can lose AE security when the *same* secret key is used for both CBC‑mode encryption and CBC‑MAC.  We give a concrete example, restrict the message space to single‑block plaintexts, and present attacks breaking both confidentiality (IND‑CPA) and integrity (INT‑CTXT).

---

## 1. Construction with a shared key
*Security parameter*: block size \(n\) (e.g., 128 bits).  A single key \(k\in\{0,1\}^\lambda\) is drawn uniformly and used for both primitives.

### 1.1 CBC‑mode encryption (random IV)
For a **one‑block** plaintext \(m\in\{0,1\}^n\):
1. Choose a random IV \(\text{IV}\in\{0,1\}^n\).
2. Compute ciphertext block \(c = E_k(m\oplus \text{IV})\) where \(E_k\) is the block‑cipher.
3. Output the ciphertext \(C = (\text{IV},c)\).
CBC encryption with a fresh IV is IND‑CPA when the key is secret.

### 1.2 CBC‑MAC (no IV)
For any string of \(n\)-bit blocks \(X = x_1\|\dots\|x_\ell\) the tag is computed by the CBC chaining with a zero IV:
\[t_0 = 0^n,\quad t_i = E_k(x_i\oplus t_{i-1})\ (1\le i\le \ell),\]
output \(\tau = t_\ell\).  CBC‑MAC with a secret key is strongly unforgeable for fixed‑length inputs.

### 1.3 EtM with the same key
*KeyGen*: draw a single \(k\) and set \(k_E = k_M = k\).
*Enc*: compute \(C = (\text{IV},c)\) as in 1.1, then compute the tag \(\tau = \text{CBC‑MAC}_k(C)\).  Output the authenticated ciphertext \((C,\tau) = (\text{IV},c,\tau)\).
*Dec*: verify \(\tau\) on the received \((\text{IV},c)\); if verification succeeds, decrypt to recover \(m\).

**Message space**: all one‑block plaintexts \(m\in\{0,1\}^n\).  This restricted space is sufficient for the attacks.

---

## 2. Attack on confidentiality (IND‑CPA)
Consider the challenge game where the adversary supplies two messages \(m_0,m_1\).  The challenger picks a random bit \(b\) and returns \((\text{IV},c,\tau)\) where
\[c = E_k(m_b\oplus \text{IV}),\qquad \tau = E_k\big(c \oplus E_k(\text{IV})\big)\]
(the second equality follows from the CBC‑MAC computation on the two‑block string \((\text{IV},c)\)).

The adversary, given the challenge tuple, can compute
\[x = E_k(\text{IV}) = c \oplus E_k^{-1}(\tau)\]
by using the block‑cipher inverse (which is efficient for a block cipher).  Knowing \(x\) allows the adversary to test each candidate message:
\[c_0 = E_k(m_0\oplus \text{IV}),\qquad c_1 = E_k(m_1\oplus \text{IV}).\]
Since the adversary knows \(x = E_k(\text{IV})\), it can recover the key‑dependent value \(E_k(\text{IV})\) and then invert the encryption to obtain the underlying plaintext candidate.  In practice the adversary simply checks whether \(c = c_0\) or \(c = c_1\); this distinguishes the challenge bit with advantage 1 (i.e. probability 1 of guessing correctly).  Hence the IND‑CPA advantage of the adversary is non‑negligible, breaking confidentiality.

---

## 3. Attack on integrity (INT‑CTXT)
The adversary obtains a valid authenticated ciphertext \((\text{IV},c,\tau)\) from the encryption oracle.  Recall that
\[\tau = E_k\big(c \oplus E_k(\text{IV})\big).\]
The adversary now chooses an *arbitrary* IV' of its own and computes
\[c' = E_k^{-1}(\tau) \oplus E_k(\text{IV'}).\]
Because the tag is unchanged, the pair \((\text{IV'},c',\tau)\) satisfies the verification equation:
\[\tau = E_k\big(c' \oplus E_k(\text{IV'})\big).\]
Thus the forged ciphertext passes the MAC check.  Decryption then yields the plaintext
\[m' = c' \oplus \text{IV'} = E_k^{-1}(\tau) \oplus E_k(\text{IV'}) \oplus \text{IV'}.
\]
The adversary can pick \(\text{IV'}\) so that the resulting plaintext is any value it desires (e.g., all‑zero).  Consequently the adversary forges a fresh ciphertext that decrypts to a valid message with probability 1, violating INT‑CTXT.

---

## 4. Summary of advantages
* **Confidentiality**: the IND‑CPA advantage is 1 (the adversary always distinguishes the challenge bit).
* **Integrity**: the INT‑CTXT advantage is 1 (the adversary always produces a successful forgery).
Both advantages are far from negligible, showing that the EtM construction collapses when the same key is reused for CBC encryption and CBC‑MAC, even though each component is individually IND‑CPA‑secure and SUF‑CMA‑secure.

---

## 5. Remarks
The failure stems from the *key‑reuse* that couples the MAC’s internal state to the encryption’s random IV.  The generic security proof for EtM assumes independent keys; reusing the key invalidates the reduction to the MAC‑forge game because the adversary can recover a value of the block‑cipher under the key (namely \(E_k(\text{IV})\)) from the tag.  This example therefore illustrates why the key‑separation requirement is essential for generic AE security.
