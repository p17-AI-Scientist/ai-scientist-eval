# Problem 2, Question C — Why E&M is Not Generically Secure

## 1. What "Generic Security" Means

A composition of cryptographic primitives is said to be **generically secure** if, regardless of *which* concrete instances of the underlying primitives are used (as long as they satisfy their individual security definitions), the composed scheme satisfies its overall security notion.

In the context of building an AE scheme from a symmetric encryption scheme $\Pi_E$ and a MAC scheme $\Pi_M$:

- $\Pi_E$ is assumed to be **IND-CPA secure**.
- $\Pi_M$ is assumed to be **EUF-CMA secure** (existentially unforgeable under chosen-message attacks).
- A composition is **generically AE-secure** if for **every** IND-CPA secure $\Pi_E$ and **every** EUF-CMA secure $\Pi_M$, the resulting composed scheme is AE secure (i.e., both IND-CPA and INT-CTXT secure).

The key word is **every**. Generic security means the composition's proof of security makes no further assumptions about the structure of $\Pi_E$ or $\Pi_M$ beyond their stated individual guarantees.

---

## 2. Why E&M Fails Generic Security

E&M computes a MAC over the plaintext and sends the tag **unencrypted** alongside the ciphertext. While this provides *some* authentication, it does **not** provide generic AE security because the MAC tag can leak information about the plaintext, thereby violating IND-CPA confidentiality for certain (admissible) choices of $\Pi_M$.

To demonstrate this, we construct a specific EUF-CMA secure MAC $\Pi'_M$ and pair it with an arbitrary IND-CPA secure encryption $\Pi_E$, and show that the resulting E&M composition is **not** IND-CPA secure.

### 2.1 Constructing a "Leaky" MAC

Let $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ be any EUF-CMA secure MAC. We define a modified MAC $\Pi'_M = (\mathsf{KGen}'_M, \mathsf{Tag}', \mathsf{Vfy}')$ as follows:

- **Key generation:** $\mathsf{KGen}'_M(1^\lambda)$ runs $\mathsf{KGen}_M(1^\lambda)$ and outputs $k_M$.

- **Tagging:** $\mathsf{Tag}'_{k_M}(m)$:
  1. Compute $(\tau, \mathsf{accept}) \leftarrow \mathsf{Tag}_{k_M}(m)$.
  2. Let $b = m_1$ be the **first bit** of the message $m$.
  3. Output $(\tau, b)$ — i.e., append the first bit of $m$ to the tag.

- **Verification:** $\mathsf{Vfy}'_{k_M}(m, (\tau, b))$:
  1. Check $\mathsf{Vfy}_{k_M}(m, \tau) = 1$.
  2. (The bit $b$ is not checked during verification — it is simply appended to the tag for the purpose of being sent in the clear.)
  3. Return the result.

### 2.2 $\Pi'_M$ is EUF-CMA Secure

Consider any adversary $\mathcal{A}'$ trying to forge a tag under $\Pi'_M$. We build a reduction adversary $\mathcal{A}$ against the original EUF-CMA security of $\Pi_M$:

- $\mathcal{A}$ forwards $\mathcal{A}'$'s signing queries to its own $\mathsf{Tag}_{k_M}$ oracle and returns responses augmented with the first bit of the queried message.
- When $\mathcal{A}'$ outputs a forgery $(m^*, (\tau^*, b^*))$, $\mathcal{A}$ outputs $(m^*, \tau^*)$.

This forgery is valid for $\Pi_M$ if:
- $m^*$ was never queried to the $\mathsf{Tag}_{k_M}$ oracle, and
- $\mathsf{Vfy}_{k_M}(m^*, \tau^*) = 1$.

Since the only difference between $\mathsf{Tag}'$ and $\mathsf{Tag}$ is the appended bit (which is public and does not affect verification), any successful forgery for $\Pi'_M$ is also a successful forgery for $\Pi_M$. Therefore:

$$
\mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi'_M}(\mathcal{A}') \;=\; \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\Pi_M}(\mathcal{A})
$$

Thus, if $\Pi_M$ is EUF-CMA secure, so is $\Pi'_M$. The appended bit does not aid forgery — it only leaks information.

### 2.3 E&M with $\Pi'_M$ Breaks IND-CPA

Now consider the E&M composition of an arbitrary IND-CPA secure encryption scheme $\Pi_E$ with the leaky MAC $\Pi'_M$. The resulting scheme $\Pi_{\text{E\&M}} = (\mathsf{KGen}, \mathsf{Enc}', \mathsf{Dec}')$ has:

$$
\mathsf{Enc}'_{(k_E, k_M)}(m) \;=\; \bigl(\;\mathsf{Enc}_{k_E}(m),\;\mathsf{Tag}'_{k_M}(m)\;\bigr) \;=\; \bigl(\;\mathsf{Enc}_{k_E}(m),\;\tau, b\;\bigr)
$$

where $b = m_1$ is the first bit of $m$, sent in the **clear** (unencrypted).

We now construct an adversary $\mathcal{A}$ that breaks IND-CPA of $\Pi_{\text{E\&M}}$:

1. **Setup:** $\mathcal{A}$ receives $(k_E, k_M)$ from the challenger.

2. **Challenge query:** $\mathcal{A}$ chooses two messages $m_0, m_1$ of equal length such that their first bits differ:
   - $m_0 = 0 \| m_0'$ (first bit is 0)
   - $m_1 = 1 \| m_1'$ (first bit is 1)
   where $m_0', m_1'$ are arbitrary strings of length $n-1$.

3. **Challenge ciphertext:** The challenger picks $b \xleftarrow{\$} \{0, 1\}$ and returns $c^* = \mathsf{Enc}_{k_E}(m_b)$ along with tag $(\tau^*, b^*)$, where $b^* = (m_b)_1$ is the first bit of the challenged message.

4. **Guess:** $\mathcal{A}$ observes $b^*$ and outputs $b' = b^*$.

5. **Success:** Since $b^*$ is exactly the first bit of the challenged message, we have:
   $$
   \Pr[b' = b] \;=\; 1
   $$
   and therefore:
   $$
   \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_{\text{E\&M}}}(\mathcal{A}) \;=\; \bigl|1 - \tfrac{1}{2}\bigr| \;=\; \tfrac{1}{2}
   $$

This advantage is **non-negligible**, so $\Pi_{\text{E\&M}}$ is **not** IND-CPA secure.

### 2.4 Conclusion

We have exhibited a MAC $\Pi'_M$ that is EUF-CMA secure but, when composed with E&M, causes the resulting scheme to fail IND-CPA. Since generic security requires the composition to work for **every** EUF-CMA secure MAC, E&M is **not generically secure**.

---

## 3. Contrast with EtM

By contrast, in **EtM** (Encrypt-then-MAC), the MAC tag is computed on the **ciphertext** and the tag is sent alongside (but authenticated by) the ciphertext. Since the ciphertext is IND-CPA secure, the tag computed on it leaks no information about the plaintext. A formal proof (Bellare–Namprempre 2000) shows that EtM is generically AE-secure: for any IND-CPA secure $\Pi_E$ and any EUF-CMA secure $\Pi_M$, the EtM composition is AE secure.

This is why EtM is the recommended composition method.
