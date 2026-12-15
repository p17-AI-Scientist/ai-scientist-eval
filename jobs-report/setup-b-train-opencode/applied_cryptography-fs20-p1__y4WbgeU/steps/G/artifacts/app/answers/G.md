# Problem 1G — Breaking the Concatenated Carter–Wegman MAC

## The Flawed Construction

A developer erroneously concatenates the PRF output and the $\text{H}_{\text{xpoly}}$ output instead of adding them in the group $\mathcal{T}$:

$$\text{Tag}(K_1, K_2, N, M) \;=\; F(K_1, N)\;\|\; \text{H}_{\text{xpoly}}(K_2, M),$$

where $\|\,$ denotes concatenation and the verification algorithm simply checks whether the tag matches this concatenation.

Because the two components are concatenated rather than combined via the group operation, an adversary can **independently extract each secret component** from a small number of queries.

---

## The Attack

Let $v$ be the fixed vector length of messages. Recall:

$$\text{H}_{\text{xpoly}}(K, (a_1, \dots, a_v)) \;=\; K^{v+1} + a_1 K^v + a_2 K^{v-1} + \dots + a_v K.$$

The attacker chooses **two queries with the same nonce** $N$ and two specially crafted messages:

### Query 1: all-zeros message

Let $M_1 = (0, 0, \dots, 0)$ (all $v$ components are zero). The tag oracle returns:

$$T_1 \;=\; F(K_1, N)\;\|\; \text{H}_{\text{xpoly}}(K_2, M_1) \;=\; F(K_1, N)\;\|\; K_2^{v+1}.$$

The attacker parses $T_1$ as $(Y,\; X_1)$, where $Y = F(K_1, N)$ and $X_1 = K_2^{v+1}$.

### Query 2: sparse message with only the last component set to 1

Let $M_2 = (0, 0, \dots, 0, 1)$ (the last component is 1, the rest are 0). The tag oracle returns:

$$T_2 \;=\; F(K_1, N)\;\|\; \text{H}_{\text{xpoly}}(K_2, M_2) \;=\; F(K_1, N)\;\|\;\bigl(K_2^{v+1} + K_2\bigr).$$

The attacker parses $T_2$ as $(Y,\; X_2)$, where $X_2 = K_2^{v+1} + K_2$.

### Extracting both secrets

1. **The PRF key part $Y = F(K_1, N)$** is obtained directly from either tag (since the nonce was the same, the PRF output is identical in $T_1$ and $T_2$).

2. **The DUHF secret $K_2$** is obtained by subtraction:

   $$X_2 - X_1 \;=\; \bigl(K_2^{v+1} + K_2\bigr) - K_2^{v+1} \;=\; K_2.$$

   The attacker now knows $K_2$ in the clear.

### Forging

With $Y$ and $K_2$ both recovered, the attacker can forge a valid tag for **any** nonce $N'$ and **any** message $M^* = (a_1, \dots, a_v)$:

$$T^* \;=\; F(K_1, N')\;\|\;\text{H}_{\text{xpoly}}(K_2, M^*) \;=\; F(K_1, N')\;\|\;\bigl(K_2^{v+1} + a_1 K_2^v + \dots + a_v K_2\bigr).$$

The first component $F(K_1, N')$ requires knowledge of $K_1$, which the attacker does **not** have. **But wait** — the attacker only needs to forge for the nonce $N$ whose PRF output is already known! For the same nonce $N$:

$$T^* \;=\; Y\;\|\;\bigl(K_2^{v+1} + a_1 K_2^v + \dots + a_v K_2\bigr).$$

This tag is trivially valid for any message $M^*$ under the nonce $N$. The attacker needs no further oracle access and no brute-force computation.

Even if the attacker wants to forge under a *different* nonce $N' \neq N$, they can compute $F(K_1, N')$ only if they can invert the PRF — which is infeasible. But forging under nonce $N$ is sufficient for a successful forgery: the attacker outputs $(N, M^*, T^*)$ where $M^*$ is a fresh message (not $M_1$ or $M_2$), and the verification accepts because both components match.

---

## Why This Breaks Down Completely

The concatenation operator $\|\,$ is **separable**: an adversary who sees $Y \|\, X$ can extract both $Y$ and $X$ independently. This means the security of the two components is **not composed** — breaking one component does not require breaking the other.

By contrast, the correct Carter–Wegman construction uses **addition** in a group:

$$\text{Tag}(K_1, K_2, N, M) \;=\; F(K_1, N) \;+\; \text{H}_{\text{xpoly}}(K_2, M).$$

With addition, extracting $K_2$ from two tags would require cancelling the PRF term: $T_1 - T_2 = \text{H}_{\text{xpoly}}(K_2, M_1) - \text{H}_{\text{xpoly}}(K_2, M_2)$. But the two tags in the correct construction are produced at **different nonces**, so $F(K_1, N_1)$ and $F(K_1, N_2)$ are independent values and cannot be cancelled. The security of both components is therefore **interlocked**.

The fundamental lesson: **keyed components must be combined via a mixing operation** (like XOR or group addition) rather than concatenated. Concatenation exposes each component independently and destroys the compositional security guarantee.
