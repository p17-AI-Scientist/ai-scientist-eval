# Problem 1G — Breaking Concatenated Carter-Wegman MAC

## The Broken Construction

The correct Carter-Wegman tag is:

$$
\textsf{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M) \quad \text{(addition in group } \mathcal{T}).
$$

The developer instead **concatenates** the outputs:

$$
\textsf{Tag}^*(K_1, K_2, N, M) = F(K_1, N) \,\|\, H(K_2, M),
$$

where $\| $ denotes concatenation. The verification checks that the first component equals $F(K_1, N)$ and the second component equals $H(K_2, M)$ independently.

---

## Attack

The adversary $A$ proceeds as follows:

### Step 1: Query Two Messages

$A$ chooses two distinct messages $M_1, M_2$ of the same length (say, length $v = 1$ for simplicity) and two distinct nonces $N_1, N_2$. Queries the tag oracle:

$$
(N_1, M_1) \mapsto \bigl(F(K_1, N_1) \,\|\, H(K_2, M_1)\bigr),
$$
$$
(N_2, M_2) \mapsto \bigl(F(K_1, N_2) \,\|\, H(K_2, M_2)\bigr).
$$

From these responses, $A$ learns the hash values $h_1 = H(K_2, M_1)$ and $h_2 = H(K_2, M_2)$ independently, as well as the PRF outputs $F(K_1, N_1)$ and $F(K_1, N_2)$.

### Step 2: Recover the Hash Key $K_2$

The hash function is $\text{H}_{\text{xpoly}}$. For messages of length $v = 1$, let $M_1 = (a_1)$ and $M_2 = (b_1)$ where $a_1 \neq b_1$. Then:

$$
h_1 = \text{H}_{\text{xpoly}}(K_2, (a_1)) = K_2^2 + a_1 K_2,
$$
$$
h_2 = \text{H}_{\text{xpoly}}(K_2, (b_1)) = K_2^2 + b_1 K_2.
$$

Subtracting:

$$
h_1 - h_2 = (a_1 - b_1) K_2.
$$

Since $a_1 \neq b_1$, the difference $(a_1 - b_1)$ is invertible in the field $\mathbb{F}$. The adversary computes:

$$
K_2 = \frac{h_1 - h_2}{a_1 - b_1}.
$$

The adversary has **fully recovered the hash key** $K_2$. (For messages of arbitrary but equal length $v$, two evaluations of a degree-$(v+1)$ polynomial at point $K_2$ yield two polynomial equations in one unknown, which can be solved by eliminating the leading term and factoring, or for general $v$, by interpolating.)

### Step 3: Forge for Any Message

Let $M^*$ be any message chosen by the adversary, with $M^* \neq M_1$. The adversary picks $N_1$ (the nonce from the first query) and computes:

$$
h^* = \text{H}_{\text{xpoly}}(K_2, M^*),
$$

using the recovered key $K_2$. The adversary then produces the forgery:

$$
(N^*, M^*, T^*) = (N_1, M^*, F(K_1, N_1) \,\|\, h^*).
$$

This is a **valid forgery** because:
- $\textsf{Vfy}(K_1, K_2, N_1, M^*, T^*)$ checks that the first component equals $F(K_1, N_1)$ — which it does (copied from the oracle response to query $(N_1, M_1)$), and the second component equals $H(K_2, M^*)$ — which it does (computed with the recovered $K_2$).
- The forgery tuple $(N_1, M^*, T^*)$ is **fresh**: it differs from the query $(N_1, M_1, T_1)$ because $M^* \neq M_1$ (and hence $h^* \neq h_1$ with overwhelming probability, since xpoly is an $\epsilon$-DUHF and the adversary chose $M_1 \neq M^*$).

---

## Why the Broken Construction Fails

The **security of Carter-Wegman relies on addition (XOR)**, not concatenation. The addition provides a critical masking property:

| Aspect | **Correct (addition)** | **Broken (concatenation)** |
|---|---|---|
| **Fresh nonce** | PRF output masks $H(K_2, M)$; tag is uniformly random in $\mathcal{T}$ | PRF output revealed separately; no masking at all |
| **Reused nonce** | PRF masks cancel algebraically; security reduces to DUHF | PRF output revealed; hash key recoverable |

The key insight: with addition, the adversary sees only the **sum** $F(K_1, N) + H(K_2, M)$, which is a uniformly random group element (for fresh nonces) and hides the hash output. With concatenation, both components are **exposed independently**, allowing the adversary to (1) learn hash evaluations, (2) recover the hash key $K_2$ from two polynomial evaluations, and (3) forge the hash component for any message. The PRF output is also revealed, allowing reuse for a previously-seen nonce.

This demonstrates why the **algebraic structure** of Carter-Wegman (addition of a pseudorandom mask over a hash) is essential — treating the components independently by concatenation completely breaks the scheme.
