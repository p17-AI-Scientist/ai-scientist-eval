# Problem 1G — Breaking the Concatenation-Based Carter-Wegman MAC

## The Flawed Construction

The developer replaces the group addition with **concatenation**:

$$\text{Tag}(K, M, N) \;=\; F(K_1, N) \;\Vert\; \text{H}_{\text{xpoly}}(K_2, M),$$

where $K = (K_1, K_2)$, $N$ is the nonce, and $M \in \mathcal{M}$.

The verification algorithm is adjusted accordingly: split $T$ into two parts,
check that the first part equals $F(K_1, N)$ and the second part equals
$\text{H}_{\text{xpoly}}(K_2, M)$.

---

## The Attack

The key observation is that **the two components are completely separated**.
The adversary can directly read the PRF output and the hash output from each
tag, independently.

### Step 1: Obtain two tags

The adversary queries the tag oracle for **two chosen pairs** $(N, M_1)$ and
$(N, M_2)$ — notably using the **same nonce** $N$ (which the adversary is free
to choose). The tags returned are:

$$T_1 \;=\; F(K_1, N) \;\Vert\; \text{H}_{\text{xpoly}}(K_2, M_1)$$
$$T_2 \;=\; F(K_1, N) \;\Vert\; \text{H}_{\text{xpoly}}(K_2, M_2).$$

The adversary splits both tags and directly reads:
- $y \;=\; F(K_1, N)$ from the first part of either tag,
- $h_1 \;=\; \text{H}_{\text{xpoly}}(K_2, M_1)$ and $h_2 \;=\; \text{H}_{\text{xpoly}}(K_2, M_2)$ from the second parts.

### Step 2: Choose messages to reveal $K_2$

The adversary chooses $M_1$ and $M_2$ specifically to make interpolation easy.

Let $\mathbb{F}$ be the field used by $\text{H}_{\text{xpoly}}$. Recall:

$$\text{H}_{\text{xpoly}}(K_2, (a_1, \dots, a_v)) \;=\; K_2^{v+1} + a_1 K_2^v + \cdots + a_v K_2.$$

The adversary picks:

- **$M_1 = \varepsilon$** (the empty message, $v = 0$):

  $$\text{H}_{\text{xpoly}}(K_2, \varepsilon) \;=\; K_2^{0+1} \;=\; K_2.$$

  From $h_1$, the adversary **directly learns $K_2$**.

- **$M_2 = (0)$** (a single-element message with $a_1 = 0$, $v = 1$):

  $$\text{H}_{\text{xpoly}}(K_2, (0)) \;=\; K_2^{1+1} + 0 \cdot K_2^{1} \;=\; K_2^2.$$

  This confirms consistency ($h_2$ should equal $h_1^2$) but is not strictly
  needed for the attack — $M_1$ alone suffices to recover $K_2$.

Thus, after two queries, the adversary knows $K_2$ and $F(K_1, N)$.

### Step 3: Forge for any message

For **any** new message $M^* = (a_1, \dots, a_v)$, the adversary computes the correct hash value:

$$h^* \;=\; \text{H}_{\text{xpoly}}(K_2, M^*) \;=\; K_2^{v+1} + a_1 K_2^v + \cdots + a_v K_2,$$

using the recovered $K_2$.

The adversary then constructs a valid tag:

$$T^* \;=\; F(K_1, N) \;\Vert\; h^* \;=\; F(K_1, N) \;\Vert\; \text{H}_{\text{xpoly}}(K_2, M^*).$$

This tag verifies correctly under the key $(K_1, K_2)$ because:
- The first part matches $F(K_1, N)$,
- The second part matches $\text{H}_{\text{xpoly}}(K_2, M^*)$.

### Step 4: The forgery is valid

The forgery $(N, M^*, T^*)$ is valid for any message $M^* \notin \{M_1, M_2\}$
(because $M^*$ has not been tagged before). Since the nonce $N$ is the same as
used in queries, this is a valid forgery in a model that allows **nonce reuse**
in the forgery as long as the $(M^*, N)$ pair is new — which is the standard
model for existential unforgeability (EUF).

---

## Why This Breaks the Carter-Wegman Construction

The security of the Carter-Wegman construction relies on the PRF and hash
outputs being **mixed together** in a group operation ($+$). This mixing serves
two purposes:

1. **For fresh nonces:** The PRF term $F(K_1, N)$ acts as a one-time pad on the
   hash, making the entire tag unpredictable.

2. **For reused nonces:** When nonces are repeated, the identical PRF terms cancel
   in the difference, leaving only the hash difference — which the $\epsilon$-DUHF
   property renders unpredictable.

With **concatenation**, the mixing is completely broken:
- The PRF and hash outputs are independently visible, so the adversary learns
  both $F(K_1, N)$ and $\text{H}_{\text{xpoly}}(K_2, M)$ for each query.
- The hash component can be fully reversed (polynomial interpolation) to recover
  the hidden key $K_2$, which is the foundation of the $\epsilon$-DUHF security.
- With $K_2$ recovered, the adversary can compute $\text{H}_{\text{xpoly}}(K_2, M^*)$
  for **any** message $M^*$, completely breaking the scheme.

In short, concatenation exposes both components independently, nullifying both
the PRF-based freshness guarantee and the DUHF-based misuse resistance. The
group addition is not a cosmetic choice — it is essential for security.
