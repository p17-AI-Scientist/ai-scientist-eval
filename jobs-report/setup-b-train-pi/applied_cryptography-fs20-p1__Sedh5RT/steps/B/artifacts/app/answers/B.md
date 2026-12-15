# Problem 1 – Question B

**Construction**

Let
- \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be the PRF used in part (a), and
- \(H : \mathcal{X}' \rightarrow \mathcal{X}\) be a hash (pre‑processing) function.

Define the MAC scheme for messages in \(\mathcal{X}'\) as follows:

* **Key generation**: Sample a uniform key \(K \gets \{0,1\}^k\).
* **Tag**: On input a message \(M' \in \mathcal{X}'\), compute
  \[
  \text{Tag}(K, M') \;:=\; F\bigl(K,\, H(M')\bigr).
  \]
* **Verify**: Given a pair \((M',\tau)\), accept iff
  \[\tau \stackrel{?}{=} F\bigl(K, H(M')\bigr).
  \]
  (Equivalently, recompute the tag and compare.)

The construction simply hashes the message into the domain \(\mathcal{X}\) of the PRF and then applies the PRF‑based MAC from part (a).

---

**Required property of \(H\)**

For the resulting MAC to be *strongly* unforgeable we need that an adversary cannot produce two *different* messages that yield the same PRF input.  Formally we require **collision resistance** of \(H\):

> No polynomial‑time adversary can find a pair \((M_1',M_2')\) with \(M_1' \neq M_2'\) such that \(H(M_1') = H(M_2')\), except with negligible probability.

Why this suffices:
- If an adversary ever outputs a forgery \((M'^*,\tau^*)\) where \(M'^*\) was never queried to the Tag oracle, the only way it could succeed without breaking the underlying PRF is by causing a collision: the adversary would need \(H(M'^*) = H(M_i')\) for some previously queried message \(M_i'\) (so that it can reuse the tag it already knows).  Collision resistance guarantees that this event happens only negligibly often.
- When \(M'^*\) is a *new* value in \(\mathcal{X}'\) with a fresh hash output, the forgery reduces to forging the PRF‑based MAC on the new input \(H(M'^*)\), which is impossible except with the PRF advantage (as shown in part (a)).

Thus, assuming \(F\) is a secure PRF (as proved in part (a)) and \(H\) is collision‑resistant, the composed scheme is strongly unforgeable for messages drawn from \(\mathcal{X}'.\)

---

*No formal proof is required for this part; the construction and the needed property have been stated clearly.*
