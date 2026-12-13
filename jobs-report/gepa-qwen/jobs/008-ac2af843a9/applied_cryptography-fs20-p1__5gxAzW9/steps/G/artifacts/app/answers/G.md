# Problem 1G — Breaking the Concatenation Variant of Carter-Wegman

## The Broken Construction

The developer implements the tag by **concatenating** the PRF and $\text{H}_{\text{xpoly}}$ outputs:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \,\|\, H_{\text{xpoly}}(K_2, M)$$

The verifier accepts $T = T_{\text{prf}} \,\|\, T_{\text{duhf}}$ iff $T_{\text{prf}} = F(K_1, N)$ and $T_{\text{duhf}} = H_{\text{xpoly}}(K_2, M)$.

---

## Why the Scheme is Broken

The concatenation approach fundamentally fails because:

1. **The PRF component is deterministic per nonce.** When the same nonce is used, the PRF output is identical and can be directly extracted from the tag.
2. **The DUHF component is revealed in full.** Unlike the correct construction $F(K_1, N) + H(K_2, M)$ where the PRF value hides the hash value, concatenation exposes the hash output directly.
3. **$H_{\text{xpoly}}$ is a polynomial in the key $K_2$.** Knowing two evaluations of this polynomial with carefully chosen messages allows the adversary to recover $K_2$ entirely.

---

## Forgery Attack (Two Queries)

The adversary proceeds as follows, choosing both queries with the **same nonce** $N$:

**Step 1.** Query the tag oracle for $(N, M_0)$ where $M_0 = (0, 0, \dots, 0)$ is the all-zero message of some length $v$. Receive:

$$T_0 = T_{\text{prf}} \,\|\, T_0^{\text{duhf}}$$

where $T_0^{\text{duhf}} = H_{\text{xpoly}}(K_2, M_0) = K_2^{v+1}$. The adversary now knows $K_2^{v+1} = T_0^{\text{duhf}}$.

**Step 2.** Query the tag oracle for $(N, M_1)$ where $M_1 = (1, 0, \dots, 0)$ is the message with first coefficient $1$ and the rest zero (same length $v$). Receive:

$$T_1 = T_{\text{prf}} \,\|\, T_1^{\text{duhf}}$$

where $T_1^{\text{duhf}} = H_{\text{xpoly}}(K_2, M_1) = K_2^{v+1} + K_2^v$. Since the nonce is the same, $T_{\text{prf}}$ is the same value as in $T_0$, which the adversary can extract directly.

The adversary computes:

$$K_2^v = T_1^{\text{duhf}} - T_0^{\text{duhf}}$$

and recovers the key:

$$K_2 = \frac{K_2^{v+1}}{K_2^v} = \frac{T_0^{\text{duhf}}}{T_1^{\text{duhf}} - T_0^{\text{duhf}}}$$

**Step 3.** For **any** message $M^* = (a_1, \dots, a_v)$ of length $v$, the adversary computes:

$$H_{\text{xpoly}}(K_2, M^*) = K_2^{v+1} + a_1 \cdot K_2^v + a_2 \cdot K_2^{v-1} + \dots + a_v \cdot K_2$$

using the now-known value of $K_2$ and its powers (all computable from $K_2$). The adversary also extracts $T_{\text{prf}}$ from $T_0$ (or $T_1$).

**Step 4.** The adversary outputs the forgery:

$$(N, M^*,\; T_{\text{prf}} \,\|\, H_{\text{xpoly}}(K_2, M^*))$$

---

## Why the Forgery Succeeds

The forged tag passes verification because:

1. The PRF component: $T_{\text{prf}} = F(K_1, N)$ — correct for nonce $N$.
2. The DUHF component: $H_{\text{xpoly}}(K_2, M^*)$ — correct for message $M^*$.

The forgery is new (the pair $(N, M^*)$ was not queried), so the scheme is completely broken.

---

## Why the Correct Construction Avoids This

In the correct Carter-Wegman construction, the tag is:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H_{\text{xpoly}}(K_2, M)$$

The two components are combined via the group operation, so neither is revealed independently. An adversary learning $F(K_1, N_i) + H(K_2, M_i)$ from a tag query cannot separate the two parts, and thus cannot recover $K_2$ even with multiple queries. This is precisely why the DUHF and PRF must be combined (not concatenated) for the construction to be secure.
