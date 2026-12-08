

The security of the Carter-Wegman MAC construction relies on the fact that the PRF output acts as a **one-time pad** (mask) for the hash value when the nonce is unique, and the **difference unpredictability** of the hash function guarantees security when the nonce is reused.

Here is the reasoning for the two cases:

**Case 1: The adversary outputs a forgery for a fresh (unused) nonce.**
Suppose the adversary queries the tag oracle for $(N, M)$ and receives $T = F(K_1, N) + H(K_2, M)$. The adversary attempts to forge a tag $T^*$ for a new message $M^*$ under a **fresh nonce** $N^*$ (where $N^* \neq N$).
*   The term $F(K_1, N^*)$ is the output of a PRF for a fresh, unused input. By the pseudorandomness of $F$, $F(K_1, N^*)$ is computationally indistinguishable from a truly random value and is independent of any value generated in previous queries.
*   Consequently, the term $F(K_1, N^*)$ acts as a perfect one-time pad masking the hash value $H(K_2, M^*)$.
*   The adversary has no information about $F(K_1, N^*)$ and no way to predict the valid tag $T^* = F(K_1, N^*) + H(K_2, M^*)$. The probability of successfully guessing $T^*$ is negligible (bounded by the PRF advantage).

**Case 2: The adversary outputs a forgery for a reused nonce.**
Suppose the adversary queries the tag oracle for $(N, M)$ and receives $T = F(K_1, N) + H(K_2, M)$. The adversary attempts to forge a tag $T^*$ for a different message $M^*$ under the **same nonce** $N$.
*   The term $F(K_1, N)$ is identical in both the known tag $T$ and the forged tag $T^*$.
*   We can analyze the relationship between the known tag and the forged tag by subtracting them:
    $$ T^* - T = [F(K_1, N) + H(K_2, M^*)] - [F(K_1, N) + H(K_2, M)] $$
    $$ T^* - T = H(K_2, M^*) - H(K_2, M) $$
*   The pseudorandom mask $F(K_1, N)$ cancels out completely. The adversary's chance of success now depends entirely on predicting the difference between the hash values of the two messages.
*   By the definition of the $\epsilon$-DUHF, the probability that $H(K_2, M^*) - H(K_2, M) = \delta$ (for any specific difference $\delta$ derived from $T^* - T$) is at most $\epsilon$.
*   Therefore, even if nonces are reused, the probability of a successful forgery is bounded by $\epsilon$.