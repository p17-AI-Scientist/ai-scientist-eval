# Problem 2, Question C — Why E&M Is Not Generically Secure

## What "Generic Security" Means

In the context of composing a symmetric encryption scheme $\mathcal{E}$ and a MAC scheme $\mathcal{M}$ into an authenticated encryption (AE) scheme, **generic security** means the following:

> For **any** encryption scheme $\mathcal{E}$ that is IND-CPA secure and **any** MAC scheme $\mathcal{M}$ that is EUF-CMA (existentially unforgeable under chosen-message attacks) secure, the generic composition is an AE scheme that is both IND-CPA secure and INT-CTXT secure.

The word *generic* is key: the composition must be secure regardless of the particular instantiation of $\mathcal{E}$ and $\mathcal{M}$, as long as each individually satisfies its own security notion. The proof must not rely on any special structural properties of the underlying schemes beyond their IND-CPA and EUF-CMA guarantees.

A generic security proof would construct, for every adversary $\mathcal{A}$ against the composed AE scheme, adversaries $\mathcal{A}_1$ against IND-CPA of $\mathcal{E}$ and $\mathcal{A}_2$ against EUF-CMA of $\mathcal{M}$, such that:

$$\text{Adv}^{\text{ae}}_{\text{E\&M}}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{ind-cpa}}_{\mathcal{E}}(\mathcal{A}_1) \;+\; \text{Adv}^{\text{euf-cma}}_{\mathcal{M}}(\mathcal{A}_2).$$

If such a reduction cannot be given — indeed, if there exist IND-CPA-secure $\mathcal{E}$ and EUF-CMA-secure $\mathcal{M}$ for which the composition is broken — then the composition is **not generically secure**.

---

## E&M Does Not Achieve Generic Security

We demonstrate that E&M is not generically secure by constructing a specific IND-CPA-secure encryption scheme $\mathcal{E}'$ and any EUF-CMA-secure MAC scheme $\mathcal{M}$ for which the E&M composition is **INT-CTXT insecure**.

### The Malleable Encryption Scheme

Let $\mathcal{E} = (\text{KGen}, \text{Enc}, \text{Dec})$ be any IND-CPA secure encryption scheme. Define a modified scheme $\mathcal{E}'$ as follows:

**Encryption** $\text{Enc}'_{k}(m)$:
1. Compute $c \leftarrow \text{Enc}_{k}(m)$.
2. Output $c \,\|\, 0$ (append a single zero bit).

**Decryption** $\text{Dec}'_{k}(c')$:
1. Parse $c'$ as $c \,\|\, b$ where $b$ is a single bit.
2. Output $\text{Dec}_{k}(c)$.

### $\mathcal{E}'$ Is IND-CPA Secure

Appending a constant bit to every ciphertext reveals no information about the plaintext. Formally, for any adversary $\mathcal{A}'$ against the IND-CPA security of $\mathcal{E}'$, we can construct an adversary $\mathcal{A}$ against the IND-CPA security of $\mathcal{E}$ as follows:

- When $\mathcal{A}'$ queries the encryption oracle on message $m$, $\mathcal{A}$ queries its own oracle on $m$ to obtain $c$, returns $c \,\|\, 0$ to $\mathcal{A}'$, and appends $0$ to the challenge ciphertext it receives.
- $\mathcal{A}$'s advantage in the IND-CPA game for $\mathcal{E}$ is **exactly** $\mathcal{A}'$'s advantage against $\mathcal{E}'$.

Since $\mathcal{E}$ is IND-CPA secure, $\mathcal{E}'$ is also IND-CPA secure.

### Attack on INT-CTXT of E&M Using $\mathcal{E}'$

Now consider the E&M composition using $\mathcal{E}'$ and any EUF-CMA-secure MAC $\mathcal{M}$. We construct an adversary $\mathcal{A}$ against INT-CTXT that succeeds with probability **1**.

**Step 1 (Query):** $\mathcal{A}$ queries the encryption oracle on an arbitrary message $m$, receiving the ciphertext
$$(c \,\|\, 0,\; t) \quad\text{where } c = \text{Enc}_{k_E}(m) \text{ and } t = \text{Tag}_{k_M}(m).$$

**Step 2 (Forge):** $\mathcal{A}$ constructs a new ciphertext by flipping the trailing bit:
$$\text{ct}^* = (c \,\|\, 1,\; t).$$
Note that $\text{ct}^* \neq (c \,\|\, 0,\; t)$, so $\text{ct}^*$ was **not** previously returned by the encryption oracle.

**Step 3 (Verification succeeds):** The challenger attempts decryption:
$$m' = \text{Dec}'_{k_E}(c \,\|\, 1) = \text{Dec}_{k_E}(c) = m.$$
The decrypted message is $m' = m$. The MAC verification is:
$$\text{Vfy}_{k_M}(m, t),$$
which **accepts** because $t = \text{Tag}_{k_M}(m)$ is a valid tag for $m$.

Therefore, $\mathcal{A}$ has produced a **valid** ciphertext ($\text{Dec}'$ does not return $\bot$) that is **new** (was not seen from the oracle), so the INT-CTXT game outputs 1. The adversary's advantage is 1, which is not negligible.

### Why the Attack Works

The attack succeeds because two independent weaknesses interact:

1. **Malleability of encryption:** The IND-CPA notion does **not** prevent ciphertext malleability. The scheme $\mathcal{E}'$ is malleable — flipping a bit in the ciphertext produces a different ciphertext that decrypts to the same message.
2. **MAC on plaintext, not ciphertext:** In E&M, the MAC is computed over the plaintext $m$, not the ciphertext. Since decryption of the modified ciphertext $(c \,\|\, 1, \cdot)$ yields the **same** plaintext $m$, the MAC verification passes with the **same** tag $t$.

In contrast, in EtM, the MAC is computed over the ciphertext $c$. Any modification to $c$ would change the input to the MAC, so the tag would no longer verify — and decryption is only attempted after verification. The EtM construction avoids this problem.

### Conclusion

Because there exists an IND-CPA-secure encryption scheme ($\mathcal{E}'$) and an EUF-CMA-secure MAC scheme ($\mathcal{M}$) for which the E&M composition is INT-CTXT insecure (with advantage 1), E&M is **not generically secure**. A generic security proof cannot be constructed for E&M because it would require properties beyond IND-CPA (such as ciphertext integrity or non-malleability) of the underlying encryption scheme.
