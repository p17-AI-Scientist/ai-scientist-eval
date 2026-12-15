# Question G: Forgery Attack on Concatenated Carter-Wegman with xpoly

## Scheme Description

In the correct Carter-Wegman construction, the tag for a nonce $N$ and message $M$ is computed as the group sum

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M),$$

where $F$ is a PRF and $H$ is a DUHF, both with outputs in the same set $\mathcal{T}$ equipped with a group operation $+$.

The developer instead **concatenates** the two outputs, producing tags of the form

$$\text{Tag}'(K_1, K_2, N, M) = \big(F(K_1, N),\; H_{\text{xpoly}}(K_2, M)\big),$$

where $H_{\text{xpoly}}$ is defined as

$$H_{\text{xpoly}}(K, (a_1, \dots, a_v)) = K^{v+1} + a_1 K^v + a_2 K^{v-1} + \cdots + a_v K.$$

The keys $K_1, K_2$ are independent and uniformly chosen. The verification algorithm checks that the tag equals the pair above.

## The Attack

The adversary proceeds as follows.

### Step 1: Query two pairs with the same nonce

Fix any nonce $N$ (e.g., $N = \texttt{0}$). The adversary makes two tag oracle queries:

- **Query 1:** Submit the pair $(N, M_1)$ where $M_1 = (0)$ is the one-element message consisting of the additive identity of the field $\mathbb{F}$. The adversary receives

  $$T_1 = \big(F(K_1, N),\; H_{\text{xpoly}}(K_2, (0))\big) = \big(F(K_1, N),\; H_1\big),$$

  where $H_1 = K_2^{1+1} + 0 \cdot K_2^1 = K_2^2$.

- **Query 2:** Submit the pair $(N, M_2)$ where $M_2 = (1)$ is the one-element message consisting of the multiplicative identity of the field $\mathbb{F}$. The adversary receives

  $$T_2 = \big(F(K_1, N),\; H_{\text{xpoly}}(K_2, (1))\big) = \big(F(K_1, N),\; H_2\big),$$

  where $H_2 = K_2^{1+1} + 1 \cdot K_2^1 = K_2^2 + K_2$.

### Step 2: Recover $K_2$ and $F(K_1, N)$

Because both queries used the **same nonce** $N$, the PRF outputs are identical: the first component of both $T_1$ and $T_2$ is $F(K_1, N)$. Therefore, the adversary **learned** $F(K_1, N)$ exactly (it is simply the first component of either tag).

For the hash component, the adversary subtracts:

$$H_2 - H_1 = (K_2^2 + K_2) - K_2^2 = K_2.$$

Thus, $K_2$ is **directly and exactly recovered** as $H_2 - H_1$ (computed in the field $\mathbb{F}$). This recovery is unconditionally correct for **all** values of $K_2 \in \mathbb{F}$, including the edge case $K_2 = 0$ (in which case $H_1 = 0, H_2 = 0$, and $K_2 = 0 - 0 = 0$).

### Step 3: Forge a tag for any message

The adversary now chooses any message $M^* = (a_1, \dots, a_{v^*})$ of arbitrary length $v^* \geq 1$ (or even the empty message) such that $(N, M^*)$ was not previously queried (any $M^* \notin \{(0), (1)\}$ suffices).

Since the adversary now knows $K_2$ exactly, they compute

$$H^* = H_{\text{xpoly}}(K_2, M^*) = K_2^{v^*+1} + a_1 K_2^{v^*} + a_2 K_2^{v^*-1} + \cdots + a_{v^*} K_2,$$

using standard field arithmetic. They also already know $F(K_1, N)$ from Step 2.

The adversary forges the tag

$$(N, M^*, T^*) = \big(N, M^*, \; (F(K_1, N), H^*)\big).$$

### Verification

The forged tag $T^*$ is accepted by the verification algorithm because:

1. **PRF component is correct:** $T^*$ uses $F(K_1, N)$ as its first component, which is exactly the value $F(K_1, N)$ that the PRF outputs on nonce $N$.

2. **Hash component is correct:** $T^*$ uses $H^* = H_{\text{xpoly}}(K_2, M^*)$ as its second component, which is the correct hash value for message $M^*$ under key $K_2$, since $K_2$ was recovered exactly.

3. **The forgery is valid:** The pair $(N, M^*)$ was not queried by the adversary (since $M^* \notin \{(0), (1)\}$), so the forged tag constitutes a successful existential forgery.

This forgery succeeds with probability **1** (unconditionally), requiring only two tag oracle queries.

## Why the Attack Works: Key Insight

The attack exploits two fatal design flaws introduced by concatenation:

1. **The PRF pad is leaked for the used nonce.** In the correct Carter-Wegman construction, $F(K_1, N)$ is masked by addition with $H(K_2, M)$, and the adversary only ever sees $F(K_1, N_i) + H(K_2, M_i)$ — never $F(K_1, N)$ in isolation. In the broken concatenated scheme, $F(K_1, N)$ appears as a standalone component in every tag. Once the adversary repeats a nonce, the PRF output for that nonce is fully exposed.

2. **The xpoly hash is algebraically invertible.** The xpoly hash function $H_{\text{xpoly}}(K_2, M)$ is a deterministic, publicly known polynomial evaluation in $K_2$. Knowing $H_{\text{xpoly}}(K_2, M)$ for two carefully chosen messages reveals $K_2$ in closed form. In the correct Carter-Wegman scheme, $H(K_2, M)$ is always mixed with $F(K_1, N)$ via group addition, so the adversary can never isolate $H(K_2, M)$ from a single tag. Concatenation separates the two components, enabling both recovery steps to proceed independently.

Together, these flaws mean the adversary recovers $F(K_1, N)$ (for the repeated nonce) and $K_2$ (unconditionally) from just two queries, rendering the MAC completely insecure with **zero** computational difficulty and **probability-1** success.
