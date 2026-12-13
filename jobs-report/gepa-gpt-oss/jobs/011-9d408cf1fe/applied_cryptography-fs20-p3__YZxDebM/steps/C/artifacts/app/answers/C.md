# Problem 3 – Question C

**Why a deterministic encryption algorithm cannot achieve IND‑CCA security**

Let a public‑key encryption scheme be \(\Pi = (\text{KGen},\text{Enc},\text{Dec})\) and suppose that the encryption algorithm \(\text{Enc}\) is *deterministic*: for a given public key \(pk\) and a plaintext \(m\) the ciphertext \(c\) is always the same, i.e. \(\text{Enc}(pk,m)=c\) with no randomness.

### Attack against IND‑CCA
Consider the IND‑CCA security game.  The adversary receives the public key \(pk\) and may query a decryption oracle arbitrarily (subject to the usual restriction that it cannot query the challenge ciphertext).  The adversary then chooses two messages \(m_0,m_1\) of equal length.

Because encryption is deterministic, the challenger’s challenge ciphertext is simply

\[\tilde{c}=\text{Enc}(pk,m_b)\]

for the hidden bit \(b\in\{0,1\}\).  The adversary can now compute the ciphertexts of *both* candidate messages on its own, because encryption requires no secret randomness:

\[c_0 = \text{Enc}(pk,m_0),\qquad c_1 = \text{Enc}(pk,m_1).\]

One of these two values must equal the challenge ciphertext \(\tilde{c}\).  The adversary makes a single decryption‑oracle query on \(c_0\) (or \(c_1\)).  If the oracle returns a valid plaintext, the adversary knows that the queried ciphertext is *not* the challenge (the game forbids querying the exact challenge ciphertext).  Consequently the other ciphertext must be the challenge, and the adversary can output the correct bit \(b\) with probability 1.

Formally, the adversary’s advantage is

\[\text{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) = \big|1 - \tfrac{1}{2}\big| = \tfrac{1}{2},\]

which is non‑negligible.  Therefore any scheme with deterministic encryption fails the IND‑CCA definition.

### Intuition
Determinism destroys the *semantic security* property: an adversary can test guesses about the plaintext simply by encrypting candidate messages and comparing ciphertexts.  IND‑CCA (and even the weaker IND‑CPA) require that ciphertexts reveal no information about the underlying plaintext beyond its length, which is impossible when encryption is deterministic.

---

*The argument shows that a deterministic public‑key encryption algorithm can be distinguished in the IND‑CCA game with certainty, so such a scheme cannot satisfy the IND‑CCA security notion.*