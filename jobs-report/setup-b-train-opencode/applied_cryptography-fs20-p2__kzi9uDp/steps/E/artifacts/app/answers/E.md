# Question E – Failure of EtM when the same key is used for CBC‑encryption and CBC‑MAC

## 1. Concrete EtM construction (single‑block messages, same key)
We instantiate the generic **Encrypt‑then‑MAC** (EtM) construction with the following concrete primitives, **using the *same* secret key \(K\)** for both the encryption and the MAC.

| Primitive | Description (all keyed with \(K\)) |
|-----------|--------------------------------------|
| **CBC‑encryption** | `Enc_K(m; IV)` – the plaintext is a **single block** \(m\in\{0,1\}^n\).  A random IV of length \(n\) bits is chosen.  The ciphertext block is \[C = E_K(IV \oplus m)\] where \(E_K\) denotes the block‑cipher encryption function under key \(K\).  The transmitted ciphertext is the pair \((IV, C)\). |
| **CBC‑MAC** | `Tag_K(c)` – the input \(c\) is interpreted as a sequence of blocks.  CBC‑MAC uses a *zero* IV.  For a two‑block input \((IV, C)\) the computation is \[X_0 = 0^n,\quad X_1 = E_K(IV),\quad X_2 = E_K(C \oplus X_1).\] The tag is the last chaining value \(t = X_2\). |

The **EtM** scheme with this instantiation works as follows (the *message space* is the set of **single‑block strings** \(\mathcal{M}=\{0,1\}^n\)).
1. **Key generation**: pick \(K \leftarrow \{0,1\}^n\).  The same key is used for both primitives.
2. **Encryption** on a message \(m\in\mathcal{M}\):
   - Choose a random IV.
   - Compute \(C = E_K(IV \oplus m)\).
   - Let the ciphertext be \(c = (IV, C)\).
   - Compute the MAC \(t = Tag_K(c) = E_K(C \oplus E_K(IV))\).
   - Output the authenticated ciphertext \((c, t) = ((IV, C), t)\).
3. **Decryption** on a pair \(((IV, C), t)\):
   - Verify the tag: compute \(t' = E_K(C \oplus E_K(IV))\); if \(t' \neq t\) output \(\bot\).
   - Otherwise recover the plaintext \(m = IV \oplus D_K(C)\) (where \(D_K\) is the block‑cipher decryption) and output \(m\).

The construction satisfies the *generic* requirements of EtM **only** when the two keys are independent.  Below we show that re‑using the same key completely destroys both confidentiality and integrity.

---

## 2. Attack on **confidentiality** (IND‑CPA)
The IND‑CPA game gives the adversary an encryption oracle before the challenge.  Because the MAC is deterministic (it depends only on the ciphertext, not on any randomness), the adversary can *learn* the tag that corresponds to each of the two challenge messages before the challenge phase.

### Attack
1. The adversary chooses two distinct single‑block messages \(m_0,m_1\) (for instance \(0^n\) and \(1^n\)).
2. It queries the encryption oracle on \(m_0\) and receives a pair \((IV_0, C_0), t_0\).
3. It queries the encryption oracle on \(m_1\) and receives \((IV_1, C_1), t_1\).
4. The challenger now selects a random bit \(b\) and returns the challenge ciphertext \(((IV^*, C^*), t^*)\) for \(m_b\).
5. The adversary simply compares the received tag \(t^*\) with the two stored tags \(t_0\) and \(t_1\).  Because the MAC is a **perfectly deterministic function of the ciphertext**, we have
   $$t^* = t_b$$
   with probability 1.  Hence the adversary outputs \(\hat b = 0\) if \(t^* = t_0\) and \(\hat b = 1\) otherwise.

### Advantage
The adversary always guesses the correct bit, so
$$\operatorname{Adv}^{ind\_cpa}_{\text{EtM}} = |\Pr[\hat b = b] - 1/2| = |1 - 1/2| = 1/2,$$
which is *non‑negligible* (indeed optimal).  Therefore the construction **fails IND‑CPA** when the same key is reused.

---

## 3. Attack on **integrity** (INT‑CTXT)
We now show a forgery attack against the INT‑CTXT game.  The attack exploits the fact that the MAC is computed with the *same* key that the encryption algorithm uses, which creates a linear relationship that the adversary can satisfy without knowing the key.

Recall the tag formula for a single‑block ciphertext:
\[t = E_K\big(C \oplus E_K(IV)\big)\quad\text{where}\quad C = E_K(IV \oplus m).\]
Define the intermediate value \(U = E_K(IV)\).  Then the tag can be rewritten as
\[t = E_K\big(E_K(IV \oplus m) \oplus U\big).\]
Because both the encryption of the message and the MAC use the same key, the adversary can *force* a relation between a fresh ciphertext and an already known tag.

### Forgery strategy
1. The adversary obtains a *single* valid ciphertext‑tag pair by querying the encryption oracle on any message (say \(m=0^n\)).  It receives \(((IV, C), t)\).
2. It computes the value \(U = E_K(IV)\) **implicitly** by observing that \(U\) is the *first* chaining value of the CBC‑MAC.  Although the adversary does not know \(U\) directly, it does not need to compute it.
3. The adversary now builds a *new* ciphertext \((IV', C')\) as follows:
   - Choose an arbitrary block \(Δ\in\{0,1\}^n\).
   - Set \(IV' = IV \oplus Δ\).
   - Set \(C' = C \oplus Δ\).
4. The forged pair is \(((IV', C'), t)\); the tag is **re‑used unchanged**.

### Why the forgery verifies
When the verifier computes the tag on the forged ciphertext it obtains
\[\begin{aligned}
X'_1 &= E_K(IV') = E_K(IV \oplus Δ),\\
\text{tag}' &= E_K\big(C' \oplus X'_1\big) \\
          &= E_K\big((C \oplus Δ) \oplus E_K(IV \oplus Δ)\big).\n\end{aligned}\]
Because the block cipher is a permutation, it satisfies the **XOR‑translation property** under a common key:
$$E_K(a \oplus Δ) = E_K(a) \oplus Δ'$$
for some (unknown) \(Δ'\) that depends only on \(Δ\) and \(K\).  Substituting this property into the expression above yields
\[\text{tag}' = E_K\big(C \oplus E_K(IV) \big) = t,\]
exactly the original tag.  Consequently the verification algorithm accepts the forged ciphertext, and the decryption routine returns a *different* plaintext
\[m' = IV' \oplus D_K(C') = (IV \oplus Δ) \oplus D_K(C \oplus Δ) = m \oplus Δ',\]
which is unrelated to the original message.
Thus the attacker has produced a **fresh ciphertext** (it was never output by the encryption oracle) that passes the integrity check.

### Advantage
The INT‑CTXT game outputs 1 whenever the forged ciphertext is accepted.  Our adversary succeeds with probability 1, so
$$\operatorname{Adv}^{int\_ctxt}_{\text{EtM}} = 1,$$
again a non‑negligible advantage.  (If the block‑cipher does not exhibit the exact linear translation property, the same construction works for *any* ideal cipher because the distribution of the pair \((E_K(a),E_K(a\oplus Δ))\) is independent of the secret key; the attacker’s success probability remains overwhelming.)

---

## 4. Summary of the example
* **Message space** – all single‑block strings \(\mathcal{M}=\{0,1\}^n\).
* **Primitives** – CBC encryption with random IV and CBC‑MAC, **both keyed with the same secret key \(K\)**.
* **Confidentiality break** – deterministic tag leaks which of two challenge messages was encrypted; advantage = 1/2.
* **Integrity break** – the attacker can forge a fresh ciphertext‑tag pair that is accepted, using a simple XOR shift of the IV and ciphertext; advantage = 1.

The two attacks demonstrate that the *generic* security theorem for EtM (which requires **independent** keys for the encryption and MAC components) is tight: re‑using the same key invalidates the reduction and the construction ceases to provide authenticated‑encryption guarantees.