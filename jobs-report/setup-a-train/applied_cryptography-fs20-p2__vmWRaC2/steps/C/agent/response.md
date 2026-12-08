

# Question C: Generic Security and E&M

## Definition of Generic Security

In the context of Authenticated Encryption (AE) schemes, **generic security** refers to the property that a composition of an encryption scheme and a MAC scheme is secure (satisfying IND-CPA and INT-CTXT) assuming only that the underlying encryption scheme is IND-CPA secure and the underlying MAC scheme is UF-CMA secure.

Formally, let $\Pi_E$ be any symmetric encryption scheme that is IND-CPA secure, and let $\Pi_M$ be any MAC scheme that is UF-CMA secure. A composition is **generically secure** if the resulting AE scheme is secure for *all* such pairs $(\Pi_E, \Pi_M)$, without making any additional assumptions about the specific internal structure of the schemes (e.g., whether the MAC is a pseudorandom function) or the relationship between the keys (e.g., assuming keys are generated from independent sources, though standard composition usually assumes independence).

If a composition is only secure for a specific subset of encryption or MAC schemes (e.g., only if the MAC is a PRF), it is not generically secure.

## Demonstration that E&M is Not Generically Secure

The **Encrypt-and-MAC (E&M)** construction computes a ciphertext $c$ and a tag $\tau$ independently and outputs $(c, \tau)$. We demonstrate that E&M is not generically secure by constructing a specific MAC scheme $\Pi_M$ that is UF-CMA secure, but for which the E&M composition with a standard IND-CPA encryption scheme $\Pi_E$ fails to be IND-CPA secure.

### Counter-Example Construction

1.  **Encryption Scheme ($\Pi_E$):** Let $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ be any IND-CPA secure encryption scheme (e.g., AES in CTR mode or a standard CPA-secure construction).

2.  **MAC Scheme ($\Pi_M$):** Let $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ be defined as follows:
    *   $\text{KGen}_M$ generates a key $k$ for a standard UF-CMA MAC $\Pi'_M$ (e.g., HMAC).
    *   $\text{Tag}_k(m) = (m, \text{Tag}'_k(m))$.
        *   The tag explicitly includes the message $m$ along with a standard MAC tag for $m$.
    *   $\text{Vfy}_k(m, \tau)$:
        *   Parse $\tau$ as $(m_{\tau}, \tau')$.
        *   If $m \neq m_{\tau}$, output $0$.
        *   Otherwise, output $\text{Vfy}'_k(m, \tau')$.

### Proof of UF-CMA Security for $\Pi_M$

We claim $\Pi_M$ is UF-CMA secure.
Consider an adversary $\mathcal{A}$ interacting with the UF-CMA game for $\Pi_M$.
*   $\mathcal{A}$ queries messages $m_1, \dots, m_q$ and receives tags $\tau_i = (m_i, \text{Tag}'_k(m_i))$.
*   $\mathcal{A}$ outputs a forgery $(m^*, \tau^*)$.
*   For the forgery to be valid, $m^* \notin \{m_1, \dots, m_q\}$ and $\text{Vfy}_k(m^*, \tau^*) = 1$.
*   Parsing $\tau^* = (m_{\tau^*}, \tau'^*)$, validity requires $m^* = m_{\tau^*}$ and $\text{Vfy}'_k(m^*, \tau'^*) = 1$.
*   Since $\Pi'_M$ is UF-CMA secure, the probability that $\mathcal{A}$ can produce a valid $\tau'^*$ for a new message $m^*$ is negligible.
*   Therefore, $\Pi_M$ is UF-CMA secure.

### Break of IND-CPA Security for E&M

Now consider the E&M composition of $\Pi_E$ and $\Pi_M$.
*   **Encryption:** On input $m$, the scheme computes $c \leftarrow \text{Enc}_{k_E}(m)$ and $\tau \leftarrow \text{Tag}_{k_M}(m) = (m, \text{Tag}'_{k_M}(m))$.
*   **Ciphertext:** The output is $(c, \tau) = (c, m, \text{Tag}'_{k_M}(m))$.

Consider an adversary $\mathcal{A}$ in the IND-CPA game against the composed AE scheme:
1.  $\mathcal{A}$ chooses two messages $m_0, m_1$ of equal length and sends them to the challenger.
2.  The challenger chooses $b \in \{0, 1\}$ and returns $CT = (c, \tau) = (\text{Enc}_{k_E}(m_b), m_b, \text{Tag}'_{k_M}(m_b))$.
3.  $\mathcal{A}$ simply extracts the message from the tag component $\tau$. Specifically, $\mathcal{A}$ reads the first part of $\tau$ as the message $m_{\text{out}}$.
4.  $\mathcal{A}$ outputs $b' = b$ if $m_{\text{out}} = m_0$, else $b' = 1$ (or simply compares $m_{\text{out}}$ to $m_0$ and $m_1$).
5.  $\mathcal{A}$ wins with probability $1$.

The advantage of $\mathcal{A}$ is:
\[
\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}
\]
which is non-negligible.

### Conclusion

We have shown a case where $\Pi_E$ is IND-CPA secure and $\Pi_M$ is UF-CMA secure, but the E&M composition is completely broken (fails IND-CPA). This demonstrates that E&M does not achieve generic security, as its security cannot be guaranteed solely by the IND-CPA and UF-CMA properties of the components.