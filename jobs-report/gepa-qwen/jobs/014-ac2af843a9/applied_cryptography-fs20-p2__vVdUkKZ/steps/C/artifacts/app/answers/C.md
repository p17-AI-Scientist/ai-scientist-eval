# Problem 2, Question C: Why E&M Is Not Generically Secure

## 1. What "Generic Security" Means

In the context of composing authenticated encryption from a symmetric encryption scheme and a MAC scheme, **generic security** means the following:

> A composition method is **generically secure** if, for **any** symmetric encryption scheme $\Pi_E$ that is IND-CPA secure and **any** MAC scheme $\Pi_M$ that is UF-CMA secure, the resulting composed scheme $\Pi_{\textsf{AE}}$ is itself an AE-secure scheme (i.e., satisfies both IND-CPA confidentiality and INT-CTXT integrity).

In other words, the security of the composition follows **universally** from the standard security guarantees of the building blocks, without requiring any additional or special properties of $\Pi_E$ or $\Pi_M$.

This is a **generic reduction**: given any adversary $\mathcal{A}$ against the composed AE scheme, one can construct adversaries $\mathcal{B}_E$ against IND-CPA of $\Pi_E$ and $\mathcal{B}_M$ against UF-CMA of $\Pi_M$ such that:

$$
\text{Adv}^{\text{ae}}_{\Pi_{\textsf{AE}}}(\mathcal{A}) \leq \text{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_E) + \text{Adv}^{\text{int-ctxt}}_{\Pi_M}(\mathcal{B}_M).
$$

If such a reduction exists for **arbitrary** choices of IND-CPA $\Pi_E$ and UF-CMA $\Pi_M$, the composition is generically secure.

---

## 2. E&M Is Not Generically Secure

E&M is **not** generically secure because the composed scheme can be insecure even when both $\Pi_E$ is IND-CPA secure and $\Pi_M$ is UF-CMA secure. The fundamental problem is:

> In E&M, the MAC tag $t = \textsf{Tag}_{K_M}(m)$ is computed over the plaintext and sent in the clear alongside the ciphertext. If the MAC scheme is UF-CMA secure but **not** a pseudorandom function (PRF), the tag may leak information about $m$, thereby compromising the confidentiality of the encryption scheme.

Since UF-CMA security does **not** imply PRF security for the MAC, E&M relies on a property of the MAC that is strictly stronger than what UF-CMA guarantees. This means E&M fails the criterion for generic security.

---

### 2.1 Concrete Counterexample

We construct a specific IND-CPA secure encryption scheme $\Pi_E$, a specific UF-CMA secure MAC scheme $\Pi_M$, and show that their E&M composition is **not** IND-CPA secure.

#### Step 1: Choose a standard IND-CPA encryption scheme

Let $\Pi_E = (\textsf{KGen}_E, \textsf{Enc}, \textsf{Dec})$ be a **stream-cipher-based encryption** scheme:

$$
\textsf{KGen}_E(1^\lambda) \to K_E,
\quad
\textsf{Enc}_{K_E}(m) = m \oplus G(K_E),
\quad
\textsf{Dec}_{K_E}(c) = c \oplus G(K_E),
$$

where $G : \{0,1\}^* \to \{0,1\}^*$ is a secure pseudorandom generator (PRG). This scheme is IND-CPA secure by the standard PRG-to-PRF/OTP argument.

#### Step 2: Start with a standard UF-CMA MAC

Let $(\textsf{Tag}, \textsf{Vfy})$ be any UF-CMA secure MAC scheme (e.g., CBC-MAC, HMAC, CMAC).

#### Step 3: Construct a modified MAC that remains UF-CMA but leaks plaintext

Define a modified MAC $(\textsf{Tag}^*, \textsf{Vfy}^*)$ as follows:

$$
\textsf{Tag}^*_{K_M}(m) = \textsf{Tag}_{K_M}(m) \,\|\, h(m),
$$

where $h : \{0,1\}^* \to \{0,1\}$ is a deterministic function that reveals one bit of information about $m$. For concreteness, let:

$$
h(m) = \bigoplus_{i=1}^{|m|} m_i \quad \text{(the parity / XOR-sum of all bits of $m$)}.
$$

The verification algorithm checks both the original tag and the parity bit:

$$
\textsf{Vfy}^*_{K_M}(m, t \,\|\, p) = \textsf{Vfy}_{K_M}(m, t) \,\wedge\, (p = h(m)).
$$

#### Step 4: $\Pi_M^* = (\textsf{KGen}_M, \textsf{Tag}^*, \textsf{Vfy}^*)$ is still UF-CMA secure

Suppose there exists an adversary $\mathcal{A}^*$ that forges a valid tag for $\Pi_M^*$. Then $\mathcal{A}^*$ must produce $(m^*, t^* \,\|\, p^*)$ with $m^*$ never queried, such that:

- $\textsf{Vfy}_{K_M}(m^*, t^*) = 1$, and
- $p^* = h(m^*)$.

The second condition is easy: $\mathcal{A}^*$ can compute $h(m^*)$ on its own, since $h$ is public and deterministic. The first condition is exactly the standard UF-CMA forgery problem for the original MAC. Therefore, any UF-CMA adversary against $\Pi_M^*$ can be turned into a UF-CMA adversary against $\Pi_M$ with the same success probability. Since $\Pi_M$ is UF-CMA secure, so is $\Pi_M^*$.

#### Step 5: E&M using $(\Pi_E, \Pi_M^*)$ is not IND-CPA secure

In the E&M composition, the ciphertext and tag are:

$$
c = \textsf{Enc}_{K_E}(m) = m \oplus G(K_E),
\qquad
t^* = \textsf{Tag}^*_{K_M}(m) = \textsf{Tag}_{K_M}(m) \,\|\, h(m).
$$

The tag (including the parity bit $h(m)$) is sent in the clear alongside $c$. An adversary can exploit this to break IND-CPA:

**Adversary $\mathcal{A}$ in the IND-CPA game:**

1. Choose two messages of the same length:
   - $m_0 = 0^n$ (the all-zero string of length $n$). Then $h(m_0) = 0$ (parity of all zeros is 0).
   - $m_1 = 1^n$ (the all-one string of length $n$). Then $h(m_1) = n \bmod 2$, which is either $0$ or $1$.
   - (If $n$ is even, pick $m_1 = 0^{n-1}1$ so that $h(m_0) = 0 \neq 1 = h(m_1)$.)

2. Send $(m_0, m_1)$ to the challenger.

3. Receive the challenge $(c^*, t^*_0 \,\|\, p^*)$, where $p^* = h(m_b)$ is the parity bit of the challenged message.

4. **Guess:** If $p^* = 0$, output $b' = 0$; if $p^* = 1$, output $b' = 1$.

Since $h(m_0) \neq h(m_1)$, the parity bit uniquely identifies which message was encrypted:

$$
\Pr[b' = b] = 1.
$$

The adversary's advantage is:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi_{\textsf{E\&M}}}(\mathcal{A}) = \Bigl| 1 - \tfrac{1}{2} \Bigr| = \tfrac{1}{2},
$$

which is **not negligible** — it is a constant.

---

### 2.2 Interpretation

The attack works because:

1. The MAC tag is sent in the **clear** in E&M (not protected by encryption).
2. The MAC $\Pi_M^*$ is UF-CMA secure but **not a PRF**: the parity function $h(m)$ is easily distinguishable from random, so $\textsf{Tag}^*$ reveals information about $m$.
3. The leaked bit directly determines the adversary's guess in the IND-CPA game.

This demonstrates that E&M **does not achieve generic security**: the security of the composition depends on the MAC being a PRF (or at least not leaking plaintext information), which is strictly stronger than UF-CMA security.

---

## 3. Why EtM Avoids This Problem

In Encrypt-then-MAC, the tag is computed over the **ciphertext** $c$, not the plaintext $m$:

$$
t = \textsf{Tag}_{K_M}(c).
$$

Even if the MAC leaks information about its input, that input is the ciphertext $c$, which is IND-CPA secure by assumption. The adversary cannot learn any information about $m$ from the tag, because $c$ itself hides all information about $m$. Thus EtM's security proof only requires UF-CMA of the MAC and IND-CPA of the encryption — making it generically secure.

---

## Summary

| Property | EtM | E&M |
|---|---|---|
| MAC input | Ciphertext $c$ | Plaintext $m$ |
| Tag in clear? | No (protected by encryption) | Yes (tag is sent unencrypted) |
| Requires MAC to be a PRF? | No | **Yes** (to avoid plaintext leakage) |
| UF-CMA + IND-CPA $\implies$ AE? | **Yes** (generic reduction) | **No** (counterexample above) |
| Generically secure? | Yes | **No** |

E&M fails generic security because the tag is sent unprotected alongside the ciphertext, and a UF-CMA MAC may leak information about the plaintext that the tag covers.
