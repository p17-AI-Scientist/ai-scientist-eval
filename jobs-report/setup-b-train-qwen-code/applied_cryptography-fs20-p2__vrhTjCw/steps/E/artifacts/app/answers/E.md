# Problem 2, Question E — EtM with Same Key for CBC-Encryption and CBC-MAC Fails AE Security

## 1. The EtM Construction with Shared Key

### Component schemes

- **CBC-encryption** $\Pi_E = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ with block cipher $E_k : \{0,1\}^n \to \{0,1\}^n$ and key $k \in \{0,1\}^\lambda$:
  - For message $m = (m_1, \dots, m_\ell) \in (\{0,1\}^n)^\ell$:
    - Choose $c_0 \xleftarrow{\$} \{0,1\}^n$ (IV).
    - $c_i = E_k(m_i \oplus c_{i-1})$ for $i = 1, \dots, \ell$.
    - Output ciphertext $C = (c_0, c_1, \dots, c_\ell)$.

- **CBC-MAC** $\Pi_M = (\mathsf{KGen}, \mathsf{Tag}, \mathsf{Vfy})$ with the **same key** $k$:
  - For message blocks $(B_1, \dots, B_\ell) \in (\{0,1\}^n)^\ell$:
    - $u_0 = 0^n$.
    - $u_i = E_k(u_{i-1} \oplus B_i)$ for $i = 1, \dots, \ell$.
    - $\tau = u_\ell$.

- **EtM composition $\Pi_{\text{EtM}}$** with shared key $k$:
  - $\mathsf{KGen}(1^\lambda)$: output $k$.
  - $\mathsf{Enc}_k(m)$:
    1. Compute $C = (c_0, \dots, c_\ell) \leftarrow \mathsf{Enc}_k^{\text{CBC}}(m)$.
    2. Compute $\tau \leftarrow \mathsf{Tag}_k^{\text{CBC-MAC}}(c_0, c_1, \dots, c_\ell)$ (the MAC is computed over the **entire ciphertext including the IV**).
    3. Output $(C, \tau)$.
  - $\mathsf{Dec}_k(C, \tau)$:
    1. If $\mathsf{Vfy}_k^{\text{CBC-MAC}}(c_0, \dots, c_\ell, \tau) = 0$, output $\perp$.
    2. Otherwise, decrypt using CBC-Dec and output $m$.

### Message space

We consider two message spaces:
- For the confidentiality attack: $\mathcal{M}_1 = \{0, 1\}^n$ (single block).
- For the integrity attack: $\mathcal{M}_2 = \{0, 1\}^{2n}$ (two blocks).

The EtM scheme supports both, so overall $\mathcal{M} = \{0, 1\}^n \cup \{0, 1\}^{2n}$.

### Security assumptions on components

- **CBC-encryption** is IND-CPA secure assuming $E_k$ is a secure pseudorandom permutation (PRP). The random IV ensures indistinguishability of encryptions.
- **CBC-MAC** is EUF-CMA secure (for fixed-length messages) assuming $E_k$ is a secure PRP.

Despite both components being individually secure, the EtM composition with the **same key** $k$ is **not** AE secure.

---

## 2. Explicit Formulas

### 2-block ciphertext $(c_0, c_1, c_2)$

The CBC-MAC tag is:
$$\tau = E_k\Bigl(E_k\bigl(E_k(c_0) \oplus c_1\bigr) \oplus c_2\Bigr)$$

### 1-block ciphertext $(c_0, c_1)$

The CBC-MAC tag is:
$$\tau = E_k\Bigl(E_k(c_0) \oplus c_1\Bigr)$$

---

## 3. Attack 1 — Breaking Confidentiality (IND-CPA)

### Message space: $\mathcal{M}_1 = \{0, 1\}^n$

#### Observation

For a single-block message $m$ with IV $r = c_0$ and ciphertext block $c_1 = E_k(m \oplus r)$, the CBC-MAC tag is:

$$\tau = E_k(E_k(r) \oplus c_1) = E_k(E_k(r) \oplus E_k(m \oplus r))$$

When $m = 0^n$:
$$\tau = E_k(E_k(r) \oplus E_k(0^n \oplus r)) = E_k(E_k(r) \oplus E_k(r)) = E_k(0^n)$$

**Crucially, the tag for message $0^n$ is always $E_k(0^n)$, regardless of the random IV $r$.** This is because $E_k(r) \oplus E_k(r) = 0^n$, and the $E_k$ evaluation on $0^n$ is constant.

For any $m \neq 0^n$, the tag is $E_k(E_k(r) \oplus E_k(m \oplus r))$, which is pseudorandom and depends on the IV.

#### Adversary $\mathcal{A}$ against IND-CPA

1. **Learning phase:** Query the EtM encryption oracle on message $m = 0^n$. Receive $(r, c_1, \tau)$ where $c_1 = E_k(r)$ and $\tau = E_k(0^n)$. Record $\tau_{\text{zero}} = E_k(0^n)$.

2. **Challenge:** Submit two distinct challenge messages $m_0 = 0^n$ and $m_1 = 1^n$ (both in $\mathcal{M}_1$).

3. **Challenge ciphertext:** Receive $(c_0^*, c_1^*, \tau^*)$ from the challenger, where $b \xleftarrow{\$} \{0,1\}$ determines the challenged message.

4. **Distinguish:**
   - If $\tau^* = \tau_{\text{zero}}$, output $b' = 0$ (guess message is $0^n$).
   - Otherwise, output $b' = 1$ (guess message is $1^n$).

#### Analysis

- If $b = 0$ (challenge was $m_0 = 0^n$): then $\tau^* = E_k(0^n) = \tau_{\text{zero}}$ always. So $\mathcal{A}$ outputs $0$ with probability 1.
- If $b = 1$ (challenge was $m_1 = 1^n$): then $\tau^* = E_k(E_k(r^*) \oplus E_k(1^n \oplus r^*))$. Since $1^n \neq 0^n$, $E_k(r^*) \oplus E_k(1^n \oplus r^*) \neq 0^n$, and the tag is a pseudorandom value that equals $\tau_{\text{zero}}$ with negligible probability $2^{-n}$. So $\mathcal{A}$ outputs $1$ with probability $1 - 2^{-n}$.

The adversary's advantage is:

$$\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_{\text{EtM}}}(\mathcal{A}) = \Bigl|\Pr[b' = b] - \tfrac{1}{2}\Bigr| = \Bigl|\tfrac{1}{2}(1) + \tfrac{1}{2}(1 - 2^{-n}) - \tfrac{1}{2}\Bigr| = \tfrac{1}{2} - 2^{-(n+1)} \approx \frac{1}{2}$$

This advantage is **non-negligible** (it is essentially $1/2$), so the EtM construction with the same key **fails IND-CPA security**.

---

## 4. Attack 2 — Breaking Integrity (INT-CTXT)

### Message space: $\mathcal{M}_2 = \{0, 1\}^{2n}$

#### Observation

For a 2-block message $(m_1, m_2)$ with IV $r$, the ciphertext is $(r, c_1, c_2)$ where $c_1 = E_k(m_1 \oplus r)$ and $c_2 = E_k(m_2 \oplus c_1)$. The CBC-MAC tag is:

$$\tau = E_k\Bigl(E_k\bigl(E_k(r) \oplus c_1\bigr) \oplus c_2\Bigr)$$

Consider messages of the form $(0^n, \alpha)$ for arbitrary $\alpha \in \{0, 1\}^n$. For such messages:
- $c_1 = E_k(0^n \oplus r) = E_k(r)$
- $c_2 = E_k(\alpha \oplus c_1) = E_k(\alpha \oplus E_k(r))$

The CBC-MAC intermediate state after the second ciphertext block is:

$$u_2 = E_k(E_k(r) \oplus c_1) = E_k(E_k(r) \oplus E_k(r)) = E_k(0^n)$$

**The intermediate state $u_2$ is always $E_k(0^n)$ for ALL messages of the form $(0^n, \alpha)$, regardless of $\alpha$ and the IV $r$.**

This is the structural vulnerability: different messages share the same CBC-MAC intermediate state, enabling the adversary to "stitch together" ciphertexts from different messages.

#### Adversary $\mathcal{A}$ against INT-CTXT

1. **Query 1:** Send $m^{(1)} = (0^n, 0^n)$ to the EtM encryption oracle.
   - The oracle chooses a random IV $r_1$ and computes:
     - $c_{1,1} = E_k(r_1)$
     - $c_{1,2} = E_k(0^n \oplus c_{1,1}) = E_k(c_{1,1}) = E_k(E_k(r_1))$
   - The CBC-MAC tag is:
     - $u_1 = E_k(r_1)$
     - $u_2 = E_k(E_k(r_1) \oplus c_{1,1}) = E_k(E_k(r_1) \oplus E_k(r_1)) = E_k(0^n)$
     - $u_3 = E_k(u_2 \oplus c_{1,2}) = E_k(E_k(0^n) \oplus c_{1,2})$
   - Oracle returns: $(r_1, c_{1,1}, c_{1,2}, \tau_1)$

2. **Query 2:** Send $m^{(2)} = (0^n, \alpha)$ to the EtM encryption oracle, for some chosen $\alpha \neq 0^n$.
   - The oracle chooses a random IV $r_2$ and computes:
     - $c_{2,1} = E_k(r_2)$
     - $c_{2,2} = E_k(\alpha \oplus c_{2,1}) = E_k(\alpha \oplus E_k(r_2))$
   - The CBC-MAC tag is:
     - $u_1 = E_k(r_2)$
     - $u_2 = E_k(E_k(r_2) \oplus c_{2,1}) = E_k(E_k(r_2) \oplus E_k(r_2)) = E_k(0^n)$
     - $u_3 = E_k(u_2 \oplus c_{2,2}) = E_k(E_k(0^n) \oplus c_{2,2})$
   - Oracle returns: $(r_2, c_{2,1}, c_{2,2}, \tau_2)$
   - Note: $\tau_2 = E_k(E_k(0^n) \oplus c_{2,2})$.

3. **Forge:** Construct the following ciphertext-tag pair:

   $$C^* = (r_1, c_{1,1}, c_{2,2}), \quad \tau^* = \tau_2$$

   In words: use the first two blocks $(r_1, c_{1,1})$ from the first oracle response and the third block $c_{2,2}$ from the second oracle response, with the tag from the second response.

#### Verification that the forgery is valid

**CBC-MAC verification:**

For the forged ciphertext blocks $(B_1, B_2, B_3) = (r_1, c_{1,1}, c_{2,2})$:

$$\begin{aligned}
u_1 &= E_k(B_1) = E_k(r_1) \\
u_2 &= E_k(u_1 \oplus B_2) = E_k(E_k(r_1) \oplus c_{1,1}) = E_k(E_k(r_1) \oplus E_k(r_1)) = E_k(0^n) \\
u_3 &= E_k(u_2 \oplus B_3) = E_k(E_k(0^n) \oplus c_{2,2})
\end{aligned}$$

Since $\tau_2 = E_k(E_k(0^n) \oplus c_{2,2})$ and $B_3 = c_{2,2}$, we have $u_3 = \tau_2 = \tau^*$. ✓ The tag verifies.

**Decryption:**

$$\begin{aligned}
m_1^* &= B_2 \oplus B_1 = c_{1,1} \oplus r_1 = E_k(r_1) \oplus r_1 \\
m_2^* &= B_3 \oplus B_2 = c_{2,2} \oplus c_{1,1} = E_k(\alpha \oplus E_k(r_2)) \oplus E_k(r_1)
\end{aligned}$$

The decrypted message is $(m_1^*, m_2^*) = (E_k(r_1) \oplus r_1,\; E_k(\alpha \oplus E_k(r_2)) \oplus E_k(r_1))$.

**This message was NOT queried to the encryption oracle:**
- The oracle was queried with $(0^n, 0^n)$ and $(0^n, \alpha)$.
- $m_1^* = E_k(r_1) \oplus r_1 \neq 0^n$ (since $E_k(r_1) \neq r_1$ with overwhelming probability for a secure block cipher — by the PRP property, $E_k(r_1)$ is indistinguishable from random).
- Therefore, $(m_1^*, m_2^*) \neq (0^n, 0^n)$ and $(m_1^*, m_2^*) \neq (0^n, \alpha)$.

**The ciphertext was NOT returned by the oracle:**
- The oracle returned $(r_1, c_{1,1}, c_{1,2})$ and $(r_2, c_{2,1}, c_{2,2})$.
- $C^* = (r_1, c_{1,1}, c_{2,2})$ differs from $(r_1, c_{1,1}, c_{1,2})$ because $c_{2,2} = E_k(\alpha \oplus E_k(r_2)) \neq E_k(E_k(r_1)) = c_{1,2}$ (since $r_1 \neq r_2$ and $\alpha \neq 0^n$).
- $C^*$ differs from $(r_2, c_{2,1}, c_{2,2})$ because $r_1 \neq r_2$.

**Conclusion:** $(C^*, \tau^*)$ is a **valid forgery**. The tag verifies, the ciphertext decrypts to a valid message, and neither the ciphertext nor the resulting plaintext was ever returned by the encryption oracle.

#### Adversarial Advantage

$$\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi_{\text{EtM}}}(\mathcal{A}) = \Pr[\text{forgery succeeds}] = 1 - \mathsf{negl}(\lambda)$$

The advantage is **non-negligible** (essentially 1), so the EtM construction with the same key **fails INT-CTXT security**.

---

## 5. Summary and Why the Attack Occurs

The fundamental reason for the failure is that the same key $k$ is used for both the encryption and the MAC. This creates **cross-talk** between the two primitives:

1. **For confidentiality:** The CBC-MAC tag for a specific plaintext value ($0^n$) becomes **independent of the random IV**, because the CBC-MAC computation involves $E_k(r) \oplus E_k(r) = 0^n$, canceling out the IV. This allows the adversary to learn the tag for $0^n$ from an oracle query and use it to distinguish in the challenge phase.

2. **For integrity:** The CBC-MAC intermediate state after processing the first two ciphertext blocks is **identical for all messages of the form $(0^n, \alpha)$**, because the second block of the ciphertext is always $c_1 = E_k(r)$ (since $m_1 = 0^n$), giving $u_2 = E_k(E_k(r) \oplus E_k(r)) = E_k(0^n)$. This enables the adversary to **stitch together** ciphertext blocks from two different oracle responses, creating a valid forgery that was never returned by the encryption oracle.

The root cause is the **key separation violation**. If different keys $k_E$ and $k_M$ were used for encryption and MAC respectively, the CBC-MAC computation would involve $E_{k_M}$ while the encryption uses $E_{k_E}$, and the XOR cancellations and intermediate-state collisions exploited above would not occur.
