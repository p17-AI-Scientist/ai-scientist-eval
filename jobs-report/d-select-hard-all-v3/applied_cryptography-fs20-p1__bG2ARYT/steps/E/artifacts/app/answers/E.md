# Question E – Security Notion for Nonce‑Based MAC Schemes

A **nonce‑based MAC** consists of three algorithms \(\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy}\) as defined in part D.  The appropriate security notion is **strong unforgeability under a nonce‑restricted chosen‑message attack** (often abbreviated **SUF‑CMA‑N**).  The definition is a small extension of the usual SUF‑CMA game that explicitly enforces freshness of the nonce.

---

## Formal Game \(\mathsf{SUF\!\!-CMA\!\-N}\)

1. **Setup.**
   - The challenger runs \(K \gets \mathsf{KGen}(1^{\lambda})\) and keeps \(K\) secret.

2. **Oracles.**
   - **Tag oracle** \(\mathcal{O}_{\text{Tag}}\): on a query \((N,M)\) the challenger checks that the nonce \(N\) has not been used before with this key.  If the check passes, it returns the tag \(T \gets \mathsf{Tag}(K,N,M)\); otherwise it returns a special failure symbol \(\bot\).  (The adversary is therefore forced to use a *fresh* nonce for each query.)
   - A verification oracle is optional; if provided it returns 1 iff \(\mathsf{Vfy}(K,N,M,T)=\text{accept}\).

3. **Forgery.**
   After any polynomial number of oracle queries, the adversary \(\mathcal{A}\) outputs a triple \((N^{*},M^{*},T^{*})\).  The output is a **successful forgery** if:
   1. \(\mathsf{Vfy}(K,N^{*},M^{*},T^{*}) = \text{accept}\) (the tag is valid), and
   2. The pair \((N^{*},M^{*})\) was never returned by the Tag oracle (i.e., the nonce‑message pair is fresh).

4. **Advantage.**
   \[\text{Adv}^{\text{SUF‑CMA‑N}}_{\mathcal{M}}(\mathcal{A}) = \Pr[\mathcal{A}\text{ wins the above game}]\]
   The probability is taken over the random key generation, any internal randomness of the scheme, and the adversary’s internal randomness.

---

## Intuition
- **Nonce freshness** prevents trivial replay attacks: the adversary cannot win by outputting a tag it already obtained from the Tag oracle, because the game rejects any reuse of the same nonce.
- **Strong unforgeability** means the adversary must produce a tag for a *new* message **or** a new nonce, even if it has seen a valid tag for the same message with a different nonce.
- The definition reduces to the standard SUF‑CMA notion when the nonce space consists of a single value (i.e., the scheme is deterministic).

---

## Relation to Standard Notions
If a nonce‑based MAC satisfies the above definition with negligible advantage for any PPT adversary, then it is also secure in the traditional SUF‑CMA model (by ignoring the nonce) and, conversely, a SUF‑CMA secure MAC becomes SUF‑CMA‑N secure when the tagging algorithm always incorporates a unique nonce.

---

**Thus, the suitable security notion for nonce‑based MAC schemes is strong unforgeability under a nonce‑restricted chosen‑message attack, which captures both the unforgeability requirement and the essential freshness property of the nonce.**