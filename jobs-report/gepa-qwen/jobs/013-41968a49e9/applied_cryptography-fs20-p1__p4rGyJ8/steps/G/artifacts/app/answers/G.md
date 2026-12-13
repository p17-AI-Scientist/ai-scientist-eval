# Problem 1G – Attack on Concatenation-Based Carter-Wegman Variant

## The Misimplemented Scheme

The developer implements the tag as:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \mathbin\| \text{H}_{\text{xpoly}}(K_2, M),$$

i.e., the PRF output and the DUHF output are simply **concatenated** (placed side by side in the tag), rather than added in the field as in the correct Carter-Wegman construction. The verification algorithm splits the tag back into its two components and checks each independently.

---

## The Attack

The adversary has access to the tag oracle and makes exactly **two** carefully chosen queries.

### Step 1: Query two messages with short, chosen encodings

The adversary chooses two messages of the form:
- $M_1 = (a_1)$ — a 1-element vector,
- $M_2 = (a_2)$ — a 1-element vector,

where $a_1, a_2 \in \mathbb{F}$ with $a_1 \neq a_2$. The adversary uses any two distinct nonces, say $N_1$ and $N_2$, and queries:

$$T_1 = \text{Tag}(K_1, K_2, N_1, M_1) = F(K_1, N_1) \mathbin\| \text{H}_{\text{xpoly}}(K_2, (a_1))$$
$$T_2 = \text{Tag}(K_1, K_2, N_2, M_2) = F(K_1, N_2) \mathbin\| \text{H}_{\text{xpoly}}(K_2, (a_2))$$

### Step 2: Extract the DUHF outputs

Because the tag is a concatenation, the adversary can split each tag into its components and read off the DUHF outputs directly:

$$h_1 = \text{H}_{\text{xpoly}}(K_2, (a_1)) = K_2^{\,2} + a_1 K_2$$
$$h_2 = \text{H}_{\text{xpoly}}(K_2, (a_2)) = K_2^{\,2} + a_2 K_2$$

(Since $v = 1$ for these messages, the polynomial is $K_2^{v+1} + a_1 K_2 = K_2^2 + a_1 K_2$.)

### Step 3: Algebraically recover $K_2$

Subtracting the two equations:

$$h_1 - h_2 = (K_2^2 + a_1 K_2) - (K_2^2 + a_2 K_2) = (a_1 - a_2) \cdot K_2$$

Since $a_1 \neq a_2$, the difference $a_1 - a_2$ is nonzero and hence invertible in the field $\mathbb{F}$. The adversary computes:

$$K_2 = (a_1 - a_2)^{-1} \cdot (h_1 - h_2).$$

The adversary has now **fully recovered the DUHF key** $K_2$ using only two queries.

### Step 4: Forge for any message

With $K_2$ known, the adversary can compute $\text{H}_{\text{xpoly}}(K_2, M)$ for **any** message $M$ and **any** vector encoding. To produce a valid forgery, the adversary chooses any new message $M^*$ (not previously queried) and reuses one of the previously used nonces, say $N_1$. The forged tag is:

$$T^* = F(K_1, N_1) \mathbin\| \text{H}_{\text{xpoly}}(K_2, M^*).$$

Both components are correct:
- $F(K_1, N_1)$ was revealed directly in $T_1$ and is simply reused.
- $\text{H}_{\text{xpoly}}(K_2, M^*)$ is computed by the adversary using the recovered key $K_2$.

The verification algorithm will accept this tag because it splits $T^*$ into two components, checks that the first equals $F(K_1, N_1)$ (which it does), and checks that the second equals $\text{H}_{\text{xpoly}}(K_2, M^*)$ (which it does, by construction).

---

## Why This Works (and Why the Correct Carter-Wegman Does Not)

In the **correct** Carter-Wegman construction, the tag is:

$$T = F(K_1, N) + \text{H}_{\text{xpoly}}(K_2, M),$$

where "$+$" is a group operation (e.g., XOR or field addition). Because the two components are mixed by addition, the adversary cannot separate $F(K_1, N_i)$ from $\text{H}_{\text{xpoly}}(K_2, M_i)$ — they only observe the sum. Even with multiple queries, the adversary has no way to algebraically solve for $K_2$, since $F(K_1, N_i)$ is unknown and (by PRF security) indistinguishable from random.

In the **misimplemented** concatenation variant, the two components are **separated** in the tag, so the adversary sees $\text{H}_{\text{xpoly}}(K_2, M_i)$ in cleartext. Since $\text{H}_{\text{xpoly}}$ is a polynomial in $K_2$ with known coefficients (chosen by the adversary via $M_i$), the adversary can simply solve the resulting system of polynomial equations to recover $K_2$ completely.

Once $K_2$ is known, the scheme offers no security for any message, because the attacker can compute the correct DUHF component for any message and pair it with a PRF output from a previously seen nonce.

---

## Efficiency

The attack requires exactly **two** tag queries and only basic field arithmetic (one subtraction and one inversion). It succeeds with probability **1** — there is no guessing involved. The forged tag is accepted with probability **1** by the verification algorithm.
