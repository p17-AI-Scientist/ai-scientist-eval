# Problem 1 – Question E

**Security notion for a nonce‑based MAC**

We use *strong unforgeability under a nonce‑freshness chosen‑message attack* (SUF‑CMA‑Nonce).  The game proceeds as follows.

1. **Setup**
   - The challenger runs `K ← KGen(1^λ)`.
   - The adversary receives oracle access to `Tag(K,·,·)`.  On each query the adversary supplies a nonce `N` and a message `M`.  The challenger checks that the pair `(K,N)` has never been used before; if it has, the query is rejected.  The oracle returns the tag `T = Tag(K,N,M)`.

2. **Forgery**
   After at most `q` queries the adversary outputs a triple `(N^*, M^*, T^*)`.
   The output is a *valid forgery* iff
   - **Validity:** `Vfy(K,N^*,M^*,T^*) = 1`.
   - **Freshness:** The nonce‑message pair `(N^*,M^*)` was **not** queried to the Tag oracle (i.e., the adversary never obtained a tag for that exact pair).
   - **Strongness:** Even if the message `M^*` has been queried with the same nonce `N^*`, the tag `T^*` must be different from the one returned by the oracle.

3. **Advantage**
   \[ \Adv^{\text{SUF‑CMA‑Nonce}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A}\ \text{wins the game}] . \]
   The MAC scheme `Π` is considered *secure* if this advantage is negligible for every PPT adversary `𝒜`.

The definition captures the requirement that nonces be used only once (freshness) and that the adversary cannot produce any new valid tag, even for a previously‑seen message, without having queried the exact `(nonce, message)` pair.
